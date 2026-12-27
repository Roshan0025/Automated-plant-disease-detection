"""
Modular Image Preprocessing & Grad-CAM Explainability Utilities.
Compatible with Keras 3 / TensorFlow 2.16+ flat Functional models.
"""

import cv2
import numpy as np
import tensorflow as tf
from PIL import Image


def preprocess_leaf_image(pil_image: Image.Image, img_size: int = 224):
    """Resize uploaded RGB image to (img_size, img_size) and prepare float32 batch tensor."""
    rgb_img = pil_image.convert("RGB").resize((img_size, img_size))
    img_uint8 = np.array(rgb_img, dtype=np.uint8)
    img_batch = np.expand_dims(img_uint8.astype(np.float32), axis=0)
    return img_uint8, img_batch


def find_last_conv_layer(model: tf.keras.Model, preferred_name: str = None) -> str:
    """Return preferred 4D conv/activation layer name if present, else auto-detect last 4D layer."""
    if preferred_name:
        try:
            model.get_layer(preferred_name)
            return preferred_name
        except ValueError:
            pass

    for layer in reversed(model.layers):
        try:
            shape = layer.output.shape
            if len(shape) == 4 and not isinstance(layer, (tf.keras.layers.InputLayer, tf.keras.layers.Rescaling)):
                return layer.name
        except Exception:
            continue
    raise ValueError("No suitable 4D convolutional layer found for Grad-CAM.")


def generate_gradcam(model: tf.keras.Model, img_batch: np.ndarray, last_conv_layer_name: str, pred_index: int):
    """Compute normalized [0, 1] Grad-CAM heatmap for the target predicted class."""
    target_layer = find_last_conv_layer(model, last_conv_layer_name)
    grad_model = tf.keras.Model(
        inputs=model.inputs,
        outputs=[model.get_layer(target_layer).output, model.output]
    )

    img_tensor = tf.cast(img_batch, tf.float32)
    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(img_tensor, training=False)
        if isinstance(predictions, list):
            predictions = predictions[0]
        class_channel = predictions[:, pred_index]

    grads = tape.gradient(class_channel, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))
    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)
    heatmap = tf.maximum(heatmap, 0) / (tf.math.reduce_max(heatmap) + 1e-8)
    return heatmap.numpy()


def build_gradcam_visuals(orig_uint8: np.ndarray, heatmap: np.ndarray, alpha: float = 0.45):
    """Return (colored_heatmap_rgb, blended_overlay_rgb) uint8 images."""
    hm_resized = cv2.resize(heatmap, (orig_uint8.shape[1], orig_uint8.shape[0]))
    hm_uint8 = np.uint8(255 * hm_resized)
    jet_bgr = cv2.applyColorMap(hm_uint8, cv2.COLORMAP_JET)
    jet_rgb = cv2.cvtColor(jet_bgr, cv2.COLOR_BGR2RGB)
    overlay_rgb = cv2.addWeighted(orig_uint8, 1.0 - alpha, jet_rgb, alpha, 0)
    return jet_rgb, overlay_rgb
