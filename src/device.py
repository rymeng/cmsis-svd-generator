from dataclasses import dataclass, field
from typing import List


@dataclass
class Field:
    name: str
    msb: str
    lsb: str
    access: str
    description: str


@dataclass
class Register:
    name: str
    address_offset: str
    size: str
    access: str
    alternate_register: str
    dim: str
    dim_increment: str
    description: str
    fields: List[Field] = field(default_factory=list)


@dataclass
class Cluster:
    name: str
    address_offset: str
    dim: str
    dim_increment: str
    register: List[Register] = field(default_factory=list)


@dataclass
class Registers:
    cluster: List[Cluster] = field(default_factory=list)
    register: List[Register] = field(default_factory=list)


@dataclass
class Interrupt:
    name: str
    value: str
    description: str


@dataclass
class AddressBlock:
    usage: str
    offset: str
    size: str


@dataclass
class Peripheral:
    derived_from: str
    name: str
    group_name: str
    header_struct_name: str
    base_address: str
    size: str
    description: str
    address_block: AddressBlock | None
    registers: Registers | None
    interrupt: List[Interrupt] = field(default_factory=list)


@dataclass
class Peripherals:
    peripheral: List[Peripheral] = field(default_factory=list)


@dataclass
class Cpu:
    name: str
    revision: str
    endian: str
    nvic_prio_bits: str
    vendor_systick_config: bool
    mpu_present: bool
    fpu_present: bool
    fpu_dp: bool
    icache_present: bool
    dcache_present: bool
    itcm_present: bool
    dtcm_present: bool


@dataclass
class Device:
    name: str
    version: str
    series: str
    vendor: str
    vendor_id: str
    description: str
    address_unit_bits: str
    width: str
    size: str
    access: str
    reset_value: str
    reset_mask: str
    cpu: Cpu
    peripherals: Peripherals
