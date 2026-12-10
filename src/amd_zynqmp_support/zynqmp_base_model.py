from pydantic import BaseModel, Field, ConfigDict, StringConstraints
from typing import Optional, Literal
from typing_extensions import Annotated

from abstract_builders.base_model import (
    Project_Model,
    External_Tools_Settings_Model,
    Dummy_Block_Model,
)

import multiprocessing


class ZynqMP_Project_Model(Project_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    type: Literal["ZynqMP"] = Field(default=..., description="The unique identifier of the project type")


class Xilinx_Tools_Settings_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    version: Annotated[str, StringConstraints(pattern=r"\d\d\d\d\.\d")] = Field(
        default=..., description="Version of the toolset to use"
    )
    max_threads_vivado: Annotated[int, Field(strict=True, gt=0)] = Field(
        default=multiprocessing.cpu_count(),
        description=(
            "Maximum number of jobs to be executed simultaneously by Vivado "
            "(If not specified, the number of CPU cores is used)"
        ),
    )


class ZynqMP_External_Tools_Settings_Model(External_Tools_Settings_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    xilinx: Xilinx_Tools_Settings_Model


class Blocks_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    atf: Dummy_Block_Model
    devicetree: Dummy_Block_Model
    fsbl: Dummy_Block_Model
    kernel: Dummy_Block_Model
    pmu_fw: Dummy_Block_Model
    ramfs: Optional[Dummy_Block_Model] = None
    rootfs: Optional[Dummy_Block_Model] = None
    ssbl: Dummy_Block_Model
    vivado: Dummy_Block_Model
    image: Dummy_Block_Model


class ZynqMP_Base_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    project: ZynqMP_Project_Model
    external_tools: ZynqMP_External_Tools_Settings_Model
    blocks: Blocks_Model
