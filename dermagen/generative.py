"""Modèles du notebook DermaGen : aucune donnée ni entraînement à l'import."""
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers

from .data import CLASSES, IMAGE_SHAPE

LATENT_DIM = 32
NUM_CLASSES = len(CLASSES)


def image_features(image):
    x = image
    for filters in (16, 32, 64):
        x = layers.Conv2D(filters, 3, strides=2, padding="same", activation="relu")(x)
    return layers.Flatten()(x)


def build_decoder(conditional=False, name="decodeur"):
    latent = keras.Input((LATENT_DIM,), name="latent")
    inputs, x = latent, latent
    if conditional:
        condition = keras.Input((NUM_CLASSES,), name="classe")
        inputs = [latent, condition]
        x = layers.Concatenate()(inputs)
    x = layers.Dense(8 * 8 * 64, activation="relu")(x)
    x = layers.Reshape((8, 8, 64))(x)
    for filters in (64, 32, 16):
        x = layers.Conv2DTranspose(filters, 4, strides=2, padding="same", activation="relu")(x)
    image = layers.Conv2D(3, 3, padding="same", activation="sigmoid")(x)
    return keras.Model(inputs, image, name=name)


def build_ae(seed=42):
    keras.utils.set_random_seed(seed)
    image = keras.Input(IMAGE_SHAPE)
    encoder = keras.Model(image, layers.Dense(LATENT_DIM)(image_features(image)))
    decoder = build_decoder(name="decodeur_ae")
    model = keras.Model(image, decoder(encoder(image)), name="AE")
    model.compile(optimizer="adam", loss="mse")
    return model


@keras.utils.register_keras_serializable(package="dermagen")
class Echantillonnage(layers.Layer):
    def call(self, inputs):
        moyenne, log_variance = inputs
        log_variance = tf.clip_by_value(log_variance, -10.0, 10.0)
        kl = -0.5 * tf.reduce_mean(
            1 + log_variance - tf.square(moyenne) - tf.exp(log_variance)
        )
        self.add_loss(0.001 * kl)
        bruit = tf.random.normal(tf.shape(moyenne))
        return moyenne + tf.exp(0.5 * log_variance) * bruit


def build_vae(conditional=False, seed=42):
    keras.utils.set_random_seed(seed)
    name = "CVAE" if conditional else "VAE"
    image = keras.Input(IMAGE_SHAPE, name="image")
    x = image_features(image)
    inputs = image
    if conditional:
        condition = keras.Input((NUM_CLASSES,), name="condition")
        x = layers.Concatenate()([x, condition])
        inputs = [image, condition]
    mean = layers.Dense(LATENT_DIM, name="moyenne")(x)
    log_variance = layers.Dense(LATENT_DIM, name="log_variance")(x)
    latent = Echantillonnage()([mean, log_variance])
    decoder = build_decoder(conditional, name=f"decodeur_{name.lower()}")
    reconstruction = decoder([latent, condition] if conditional else latent)
    model = keras.Model(inputs, reconstruction, name=name)
    model.compile(optimizer="adam", loss="mse")
    return model, decoder


def build_cgan(seed=42):
    """Renvoie les deux réseaux et une fonction de mise à jour d'un mini-lot."""
    keras.utils.set_random_seed(seed)
    generator = build_decoder(conditional=True, name="generateur_cgan")
    image = keras.Input(IMAGE_SHAPE)
    condition = keras.Input((NUM_CLASSES,))
    size = IMAGE_SHAPE[0]
    carte = layers.Dense(size * size)(condition)
    carte = layers.Reshape((size, size, 1))(carte)
    x = layers.Concatenate()([image, carte])
    for filters in (16, 32, 64):
        x = layers.Conv2D(filters, 4, strides=2, padding="same")(x)
        x = layers.LeakyReLU(negative_slope=0.2)(x)
    x = layers.Flatten()(x)
    discriminator = keras.Model([image, condition], layers.Dense(1)(x), name="discriminateur")
    opt_d = keras.optimizers.Adam(learning_rate=0.0002, beta_1=0.5)
    opt_g = keras.optimizers.Adam(learning_rate=0.0002, beta_1=0.5)
    bce = keras.losses.BinaryCrossentropy(from_logits=True)

    @tf.function(reduce_retracing=True)
    def update_gan(images, classes):
        condition = tf.one_hot(tf.cast(tf.reshape(classes, [-1]), tf.int32), NUM_CLASSES)
        n = tf.shape(images)[0]
        with tf.GradientTape() as tape_d:
            fake = tf.stop_gradient(generator(
                [tf.random.normal((n, LATENT_DIM)), condition], training=True))
            real_logits = discriminator([images, condition], training=True)
            fake_logits = discriminator([fake, condition], training=True)
            loss_d = (bce(tf.ones_like(real_logits), real_logits) +
                      bce(tf.zeros_like(fake_logits), fake_logits)) / 2
        gradients_d = tape_d.gradient(loss_d, discriminator.trainable_variables)
        opt_d.apply_gradients(zip(gradients_d, discriminator.trainable_variables))
        with tf.GradientTape() as tape_g:
            fake = generator([tf.random.normal((n, LATENT_DIM)), condition], training=True)
            scores = discriminator([fake, condition], training=False)
            loss_g = bce(tf.ones_like(scores), scores)
        gradients_g = tape_g.gradient(loss_g, generator.trainable_variables)
        opt_g.apply_gradients(zip(gradients_g, generator.trainable_variables))
        return loss_d, loss_g

    return generator, discriminator, update_gan
