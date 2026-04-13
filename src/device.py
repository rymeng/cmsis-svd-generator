from dataclasses import dataclass, field
from typing import List


@dataclass
class FieldData:
    name: str
    msb: int
    lsb: int
    access: str
    description: str


@dataclass
class FieldsData:
    field: List[FieldData] = field(default_factory=list)


@dataclass
class RegisterData:
    name: str
    address_offset: str
    size: int
    access: str
    alternate_register: str | None
    description: str
    fields: FieldsData


@dataclass
class ClusterData:
    name: str
    address_offset: str
    dim: int
    dim_increment: int
    register: List[RegisterData] = field(default_factory=list)


@dataclass
class RegistersData:
    cluster: List[ClusterData] = field(default_factory=list)
    register: List[RegisterData] = field(default_factory=list)


@dataclass
class InterruptData:
    name: str
    value: int
    description: str


@dataclass
class AddressBlockData:
    usage: str
    offset: str
    size: str


@dataclass
class PeripheralData:
    name: str
    group_name: str
    header_struct_name: str
    base_address: str
    size: int
    description: str
    address_block: AddressBlockData
    registers: RegistersData
    interrupt: List[InterruptData] = field(default_factory=list)


@dataclass
class PeripheralsData:
    peripheral: List[PeripheralData] = field(default_factory=list)


@dataclass
class CpuData:
    name: str
    revision: str
    endian: str
    nvic_prio_bits: int
    vendor_systick_config: bool
    mpu_present: bool
    fpu_present: bool
    fpu_dp: bool
    icache_present: bool
    dcache_present: bool
    itcm_present: bool
    dtcm_present: bool


@dataclass
class DeviceData:
    name: str
    version: str
    series: str
    vendor: str
    vendor_id: str
    description: str
    address_unit_bits: int
    width: int
    size: int
    access: str
    reset_value: str
    reset_mask: str
    cpu: CpuData
    peripherals: PeripheralsData
