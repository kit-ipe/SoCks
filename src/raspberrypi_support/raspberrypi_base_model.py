from pydantic import BaseModel, Field, ConfigDict, StringConstraints
from typing import Optional, Literal
from typing_extensions import Annotated

from abstract_builders.base_model import (
    Project_Model,
    External_Tools_Settings_Model,
    Dummy_Block_Model,
)

import multiprocessing


class RaspberryPi_Project_Model(Project_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    type: Literal["RaspberryPi"] = Field(default=..., description="The unique identifier of the project type")
    rpi_model: Literal["RPi_4B", "RPi_5"] = Field(
        description="The Raspberry Pi model for which the build is intended. "
        "If this setting is changed, the kernel and U-Boot configurations must be regenerated manually."
    )


class Blocks_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    kernel: Dummy_Block_Model
    # ramfs: Optional[Dummy_Block_Model] = None
    rootfs: Optional[Dummy_Block_Model] = None
    ssbl: Optional[Dummy_Block_Model] = None
    image: Dummy_Block_Model


class RaspberryPi_Base_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    project: RaspberryPi_Project_Model
    external_tools: External_Tools_Settings_Model
    blocks: Blocks_Model
