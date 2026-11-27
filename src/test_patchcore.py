from anomalib.data import MVTecAD
from anomalib.engine import Engine
from anomalib.models import Patchcore

data = MVTecAD(
    root="./datasets/MVTecAD",
    category="bottle",
    train_batch_size=4,
    eval_batch_size=4,
    num_workers=0
)

model = Patchcore(
    backbone="wide_resnet50_2",
    layers=("layer2", "layer3"),
    pre_trained=True,
    coreset_sampling_ratio=0.1,
    num_neighbors=9
)

engine = Engine(
    default_root_dir="./outputs"
)

engine.fit(
    model=model,
    datamodule=data
)

engine.test(
    model=model,
    datamodule=data
)

engine.predict(
    model=model,
    datamodule=data,
    return_predictions=True
)