import os
import json
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf

from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense
from tensorflow.keras.layers import Dropout
from tensorflow.keras.layers import GlobalAveragePooling2D
from tensorflow.keras.models import Model
from tensorflow.keras.callbacks import EarlyStopping
from tensorflow.keras.callbacks import ModelCheckpoint

#dataset Path

DATASET_PATH = r"dataset\PlantVillage-Dataset-master\raw\color"

MODEL_PATH = "models"

IMG_SIZE = (224,224)

BATCH_SIZE = 32

EPOCHS = 10


os.makedirs(MODEL_PATH, exist_ok=True)

# image Generation

train_datagen = ImageDataGenerator(

    rescale=1./255,

    validation_split=0.2,

    rotation_range=20,

    zoom_range=0.2,

    width_shift_range=0.2,

    height_shift_range=0.2,

    horizontal_flip=True,

    fill_mode="nearest"

)

# Tranning Dataset

train_generator = train_datagen.flow_from_directory(

    DATASET_PATH,

    target_size=IMG_SIZE,

    batch_size=BATCH_SIZE,

    subset="training",

    class_mode="categorical"

)

# Validation Dataset

validation_generator = train_datagen.flow_from_directory(

    DATASET_PATH,

    target_size=IMG_SIZE,

    batch_size=BATCH_SIZE,

    subset="validation",

    class_mode="categorical"

)

# Automaticaly Class Name Save Krega

class_names = list(train_generator.class_indices.keys())

print(class_names)

with open("models/class_names.json","w") as f:

    json.dump(class_names,f)


base_model = MobileNetV2(

    weights="imagenet",

    include_top=False,

    input_shape=(224,224,3)

)
base_model.trainable = False

# Clasification head

x = base_model.output

x = GlobalAveragePooling2D()(x)

x = Dropout(0.3)(x)

predictions = Dense(

    len(class_names),

    activation="softmax"

)(x)

model = Model(

    inputs=base_model.input,

    outputs=predictions

)

#Compile

model.compile(

    optimizer="adam",

    loss="categorical_crossentropy",

    metrics=["accuracy"]

)

# Callback

early_stop = EarlyStopping(

    monitor="val_loss",

    patience=3,

    restore_best_weights=True

)

checkpoint = ModelCheckpoint(

    "models/plant_disease_model.h5",

    monitor="val_accuracy",

    save_best_only=True
)

# Train

history = model.fit(

    train_generator,

    validation_data=validation_generator,

    epochs=EPOCHS,

    callbacks=[

        early_stop,

        checkpoint

    ]

)

# Accuracy Grraph

plt.figure(figsize=(8,5))

plt.plot(history.history["accuracy"])

plt.plot(history.history["val_accuracy"])

plt.legend(["Train","Validation"])

plt.title("Model Accuracy")

plt.savefig("models/accuracy.png")

#Loss Graph

plt.figure(figsize=(8,5))

plt.plot(history.history["accuracy"])

plt.plot(history.history["val_accuracy"])

plt.legend(["Train","Validation"])

plt.title("Model Accuracy")

plt.savefig("models/accuracy.png")


#Save Model

model.save("models/plant_disease_model.h5")

print("Model Saved Successfully")

