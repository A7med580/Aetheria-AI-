import tensorflow as tf
print("TensorFlow version:", tf.__version__)
a = tf.constant([[1.0, 2.0]])
b = tf.constant([[3.0, 4.0]])
c = a + b
print("Result of addition:", c)
print("TensorFlow is working!")
