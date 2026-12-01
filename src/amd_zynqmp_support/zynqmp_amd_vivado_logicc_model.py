from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

from abstract_builders.block_model import (
    Block_Model,
    Block_Project_Model,
    Build_Srcs_Model,
    Block_Project_Model_Default_Fields,
)
from amd_zynqmp_support.zynqmp_base_model import ZynqMP_Base_Model


class ZynqMP_AMD_Vivado_logicc_Block_Project_Model(Block_Project_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    build_srcs: Build_Srcs_Model = Block_Project_Model_Default_Fields.build_srcs
    name: str = Field(default=..., description="Name of the project")
    logicc_branch: str = Field(default=..., description="The branch in the logicc repo to be used")
    ignore_timing: Optional[bool] = Field(
        default=False,
        description="Call 'logicc run' with the '--ignore-timing' flag to continue building "
        "the bitfile even if timing errors occur",
    )


class ZynqMP_AMD_Vivado_logicc_Block_Model(Block_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    project: ZynqMP_AMD_Vivado_logicc_Block_Project_Model


class ZynqMP_AMD_Vivado_logicc_Blocks_Model(BaseModel):
    model_config = ConfigDict(extra="ignore")

    vivado: ZynqMP_AMD_Vivado_logicc_Block_Model = Field(
        default=..., description="Configuration of the AMD Vivado with HDL on git (Hog) block for ZynqMP devices"
    )


class ZynqMP_AMD_Vivado_logicc_Model(ZynqMP_Base_Model):
    model_config = ConfigDict(extra="forbid", strict=True)

    blocks: ZynqMP_AMD_Vivado_logicc_Blocks_Model
