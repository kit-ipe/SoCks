from pydantic import BaseModel, Field, ConfigDict, StringConstraints, AfterValidator
from typing import Optional, Literal
from typing_extensions import Annotated

import packaging.specifiers
import multiprocessing


class Project_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    def _check_version(v: str) -> str:
        try:
            packaging.specifiers.SpecifierSet(v)
        except packaging.specifiers.InvalidSpecifier:
            raise ValueError(f"string is not PEP 440-compliant: {v!r}") from None
        return v

    socks_version: Annotated[str, AfterValidator(_check_version)] = Field(
        default=..., description="The SoCks version(s) suitable for this project. Use the PEP440 syntax."
    )
    name: Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9-]+$")] = Field(
        default=..., description="The name of the project"
    )


class Make_Settings_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    max_build_threads: Annotated[int, Field(strict=True, gt=0)] = Field(
        default=multiprocessing.cpu_count(),
        description=(
            "Number of Makefile recipes to be executed simultaneously "
            "(If not specified, the number of CPU cores is used)"
        ),
    )


class External_Tools_Settings_Model(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    container_tool: Literal["docker", "podman", "none"] = Field(
        default=..., description="Container management tool to be used"
    )
    make: Optional[Make_Settings_Model] = Make_Settings_Model()


class Dummy_Block_Model(BaseModel):
    model_config = ConfigDict(extra="ignore")

    builder: str = Field(default=..., description="Builder class to be used")
