import os
import pandas
from pathlib import Path
from typing import List

import device


def get_cluster_from_df(
        df_cluster,
        peripheral_group_name: str
) -> device.Cluster:

    # Basic cluster information
    cluster_name = str(df_cluster.iloc[1, 1])
    cluster_description = str(df_cluster.iloc[2, 1])
    cluster_dim = str(df_cluster.iloc[3, 1])
    cluster_dim_increment = str(df_cluster.iloc[4, 1])

    # Declare register data class list in cluster
    register_list: List[device.Register] = []

    # Get register row index list in "ClusterXX" sheet
    register_row_idx_mask = (df_cluster.index >= 6) & (df_cluster[0].notna())
    register_row_idx_list = df_cluster.index[register_row_idx_mask].tolist()

    for register_idx, register_row_idx in enumerate(register_row_idx_list):
        # Find register row group start / end index
        register_row_group_start_idx = register_row_idx
        if register_idx < len(register_row_idx_list) - 1:
            register_row_group_end_idx = (
                (register_row_idx_list[register_idx + 1] - 1)
            )
        else:
            register_row_group_end_idx = (
                df_cluster.dropna(how="all").index[-1]
            )

        # Get register row group
        register_row_group = df_cluster.loc[
            register_row_group_start_idx:register_row_group_end_idx
        ]

        # Get register row in register row group
        register_row = register_row_group.iloc[0]

        # Get register information from register row
        register_name = str(register_row[0])
        register_address_offset = str(register_row[1])
        register_size = str(register_row[2])
        register_access = str(register_row[3])
        if register_access == "RO" or register_access == "R":
            register_access = "read-only"
        elif register_access == "WO" or register_access == "W":
            register_access = "write-only"
        else:
            register_access = "read-write"
        if pandas.isna(register_row[10]):
            register_alternate_register = ""
        else:
            register_alternate_register = str(register_row[10])
        if pandas.isna(register_row[11]):
            register_dim = ""
        else:
            register_dim = str(register_row[11])
        if pandas.isna(register_row[12]):
            register_dim_increment = ""
        else:
            register_dim_increment = str(register_row[12])
        register_data_description = (
            peripheral_group_name +
            " " +
            cluster_name +
            " " +
            str(register_row[4])
        )

        # Get field row list in register row group
        field_row_list = []
        for _, row in register_row_group.iterrows():
            if pandas.isna(row[5]) or pandas.isna(row[6]) or pandas.isna(row[7]) or pandas.isna(row[8]):
                continue
            else:
                field_row_list.append(row)

        # Get field class data list
        field_list: List[device.Field] = []
        for field_row in field_row_list:
            field_name = str(field_row[5])
            field_access = str(field_row[6])
            if field_access == "RO" or field_access == "R":
                field_access = "read-only"
            elif field_access == "WO" or field_access == "W":
                field_access = "write-only"
            else:
                field_access = "read-write"
            field_msb = str(field_row[7])
            field_lsb = str(field_row[8])
            if field_msb == field_lsb:
                filed_data_description = (
                        peripheral_group_name
                        + " "
                        + cluster_name
                        + " "
                        + register_name
                        + " "
                        + field_name
                        + " "
                        + str(field_row[5])
                        + " "
                        + "Bit: "
                        + str(field_row[9])
                )
            else:
                filed_data_description = (
                        peripheral_group_name
                        + " "
                        + cluster_name
                        + " "
                        + register_name
                        + " "
                        + field_name
                        + " ["
                        + str(int(field_msb) - int(field_lsb))
                        + ":0] "
                        + "Bits: "
                        + str(field_row[9])
                )
            # Get field data class and append to list
            field_list.append(
                device.Field(
                    name=field_name,
                    msb=field_msb,
                    lsb=field_lsb,
                    access=field_access,
                    description=filed_data_description,
                )
            )

        # Get register data class and append to list
        register_list.append(
            device.Register(
                name=register_name,
                address_offset=register_address_offset,
                size=register_size,
                access=register_access,
                alternate_register=register_alternate_register,
                dim=register_dim,
                dim_increment=register_dim_increment,
                description=register_data_description,
                fields=field_list,
            )
        )

    # Get cluster data class
    cluster = device.Cluster(
        name=cluster_name,
        address_offset=cluster_description,
        dim=cluster_dim,
        dim_increment=cluster_dim_increment,
        register=register_list,
    )

    return cluster


def get_registers_from_df(
        df_register,
        df_cluster_list,
        peripheral_group_name: str
) -> device.Registers:

    # Declare register data class list
    register_list: List[device.Register] = []

    if df_register is not None:
        # Get register row index in "Register" sheet
        register_row_idx_mask = (df_register.index >= 2) & (df_register[0].notna())
        register_row_idx_list = df_register.index[register_row_idx_mask].tolist()

        for register_idx, register_row_idx in enumerate(register_row_idx_list):
            # Find register row group start / end index
            register_row_group_start_idx = register_row_idx
            if register_idx < len(register_row_idx_list) - 1:
                register_row_group_end_row_idx = (
                    register_row_idx_list[register_idx + 1] - 1
                )
            else:
                register_row_group_end_row_idx = df_register.dropna(
                    how="all"
                ).index[-1]

            # Get register row group
            register_row_group = df_register.loc[
                register_row_group_start_idx:
                register_row_group_end_row_idx
            ]

            # Get register row in register row group
            register_row = register_row_group.iloc[0]

            # Get register information from register row
            register_name = str(register_row[0])
            register_address_offset = str(register_row[1])
            register_size = str(register_row[2])
            register_access = str(register_row[3])
            if register_access == "RO" or register_access == "R":
                register_access = "read-only"
            elif register_access == "WO" or register_access == "W":
                register_access = "write-only"
            else:
                register_access = "read-write"
            if pandas.isna(register_row[10]):
                register_alternate_register = ""
            else:
                register_alternate_register = str(register_row[10])
            if pandas.isna(register_row[11]):
                register_dim = ""
            else:
                register_dim = str(register_row[11])
            if pandas.isna(register_row[12]):
                register_dim_increment = ""
            else:
                register_dim_increment = str(register_row[12])
            register_data_description = (
                peripheral_group_name +
                " " +
                str(register_row[4])
            )

            # Get field row list in register row group
            field_row_list = []
            for _, row in register_row_group.iterrows():
                if (
                    pandas.isna(row[5])
                    or pandas.isna(row[6])
                    or pandas.isna(row[7])
                    or pandas.isna(row[8])
                ):
                    continue
                else:
                    field_row_list.append(row)

            # Get field class data list
            field_list: List[device.Field] = []
            for field_row in field_row_list:
                field_name = str(field_row[5])
                field_access = str(field_row[6])
                if field_access == "RO":
                    field_access = "read-only"
                elif field_access == "WO":
                    field_access = "write-only"
                else:
                    field_access = "read-write"
                field_msb = str(field_row[7])
                field_lsb = str(field_row[8])
                if field_msb == field_lsb:
                    filed_data_description = (
                        peripheral_group_name
                        + " "
                        + register_name
                        + " "
                        + field_name
                        + " "
                        + "Bit: "
                        + str(field_row[9])
                    )
                else:
                    filed_data_description = (
                        peripheral_group_name
                        + " "
                        + register_name
                        + " "
                        + field_name
                        + " ["
                        + str(int(field_msb) - int(field_lsb))
                        + ":0] "
                        + "Bits: "
                        + str(field_row[9])
                    )
                # Get field data class and append to list
                field_list.append(
                    device.Field(
                        name=field_name,
                        msb=field_msb,
                        lsb=field_lsb,
                        access=field_access,
                        description=filed_data_description,
                    )
                )

            # Get register data class and append to list
            register_list.append(
                device.Register(
                    name=register_name,
                    address_offset=register_address_offset,
                    size=register_size,
                    access=register_access,
                    alternate_register=register_alternate_register,
                    dim=register_dim,
                    dim_increment=register_dim_increment,
                    description=register_data_description,
                    fields=field_list,
                )
            )

    # Declare cluster data class list
    cluster_list: List[device.Cluster] = []

    # Get cluster data class and append to list
    for df_cluster in df_cluster_list:
        cluster = get_cluster_from_df(df_cluster, peripheral_group_name)
        cluster_list.append(cluster)

    # Get registers data class
    registers = device.Registers(
        cluster=cluster_list,
        register=register_list
    )

    return registers


def get_interrupt_list_from_df(
    df_interrupt, peripheral_name: str
) -> List[device.Interrupt]:

    interrupt_list: List[device.Interrupt] = []
    for index, row in df_interrupt.iterrows():
        if index == 0:
            continue
        elif (
            pandas.isna(row.iloc[0])
            or pandas.isna(row.iloc[1])
            or pandas.isna(row.iloc[2])
        ):
            continue
        else:
            interrupt_name = str(row.iloc[0])
            interrupt_value = str(row.iloc[1])
            interrupt_description = peripheral_name + " " + str(row.iloc[2])
            interrupt_list.append(
                device.Interrupt(
                    name=interrupt_name,
                    value=interrupt_value,
                    description=interrupt_description,
                )
            )

    return interrupt_list


def get_peripheral_from_excel(
    file_path: str,
) -> device.Peripheral | None:

    try:
        df_excel = pandas.ExcelFile(
            file_path, engine="openpyxl"
        )

        sheet_name_list = df_excel.sheet_names
        df_basic = pandas.read_excel(
            file_path,
            sheet_name="Basic",
            header=None,
            engine="openpyxl",
        )

        if "Interrupt" in sheet_name_list:
            df_interrupts = pandas.read_excel(
                file_path,
                sheet_name="Interrupt",
                header=None,
                engine="openpyxl",
            )
        else:
            df_interrupts = None

        if "Register" in sheet_name_list:
            df_register = pandas.read_excel(
                file_path,
                sheet_name="Register",
                header=None,
                engine="openpyxl",
            )
        else:
            df_register = None

        cluster_sheet_name_list = []
        for sheet_name in sheet_name_list:
            if sheet_name.startswith("Cluster"):
                cluster_sheet_name_list.append(sheet_name)

        df_cluster_list = []
        for cluster_sheet_name in cluster_sheet_name_list:
            df_cluster = pandas.read_excel(
                file_path,
                sheet_name=cluster_sheet_name,
                header=None,
                engine="openpyxl",
            )
            df_cluster_list.append(df_cluster)
    except Exception as e:
        print(f"[Parse Excel] Open {file_path} FAILED. {e}")
        return None

    name = str(df_basic.iloc[0, 1])
    if pandas.isna(df_basic.iloc[1, 1]):
        header_struct_name = ""
    else:
        header_struct_name = str(df_basic.iloc[1, 1])
    if pandas.isna(df_basic.iloc[2, 1]):
        group_name = ""
    else:
        group_name = str(df_basic.iloc[2, 1])
    if pandas.isna(df_basic.iloc[3, 1]):
        base_address = "0x00000000"
    else:
        base_address = str(df_basic.iloc[3, 1])
    if pandas.isna(df_basic.iloc[5, 1]):
        size = ""
    else:
        size = str(df_basic.iloc[5, 1])
    if pandas.isna(df_basic.iloc[6, 1]):
        description = ""
    else:
        description = str(df_basic.iloc[6, 1])
    if pandas.isna(df_basic.iloc[8, 1]):
        derived_from = ""
    else:
        derived_from = str(df_basic.iloc[8, 1])

    if df_interrupts is not None:
        interrupt_list = get_interrupt_list_from_df(
            df_interrupts, name
        )
    else:
        interrupt_list = []

    if derived_from == "":
        if pandas.isna(df_basic.iloc[3, 1]) or pandas.isna(df_basic.iloc[4, 1]):
            address_block = None
        else:
            base = int(str(df_basic.iloc[3, 1]), 16)
            limit = int(str(df_basic.iloc[4, 1]), 16)
            size = f"0x{limit - base:08X}"
            address_block = device.AddressBlock(
                usage="registers",
                offset="0x0",
                size=size,
            )
    else:
        address_block = None

    if derived_from == "":
        if (df_register is not None) or (df_cluster_list != []):
            if group_name == "":
                registers = get_registers_from_df(
                    df_register, df_cluster_list, group_name
                )
            else:
                registers = get_registers_from_df(
                    df_register, df_cluster_list, name
                )
        else:
            registers = None
    else:
        registers = None

    peripheral = device.Peripheral(
        derived_from=derived_from,
        name=name,
        group_name=group_name,
        header_struct_name=header_struct_name,
        base_address=base_address,
        size=size,
        description=description,
        address_block=address_block,
        registers=registers,
        interrupt=interrupt_list,
    )

    return peripheral


def get_peripherals_from_folder(
    folder_path: str,
) -> device.Peripherals | None:

    folder = Path(folder_path)

    peripheral_list: List[device.Peripheral] = []
    for excel_file in sorted(
        folder.glob("*.xlsx"), key=lambda p: p.name
    ):
        if excel_file.name in ["CPU.xlsx", "BasicInformation.xlsx"]:
            continue
        else:
            peripheral = get_peripheral_from_excel(str(excel_file))
            if peripheral is not None:
                peripheral_list.append(peripheral)

    peripherals = device.Peripherals(
        peripheral=peripheral_list
    )
    return peripherals


def get_cpu_from_folder(folder_path: str) -> device.Cpu | None:

    folder = Path(folder_path)

    cpu_excel_file_path = os.path.join(folder, "CPU.xlsx")
    try:
        df_cpu = pandas.read_excel(
            cpu_excel_file_path, header=None, engine="openpyxl"
        )
    except Exception as e:
        print(f"[Parse Excel] Open CPU.xlsx FAILED. {e}")
        return None

    name = str(df_cpu.iloc[0, 1])
    revision = str(df_cpu.iloc[1, 1])
    endian = str(df_cpu.iloc[11, 1])
    nvic_prio_bits = str(df_cpu.iloc[3, 1])
    vendor_systick_config = str(df_cpu.iloc[4, 1]).lower() == "true"
    mpu_present = str(df_cpu.iloc[2, 1]).lower() == "true"
    fpu_present = str(df_cpu.iloc[5, 1]).lower() == "true"
    fpu_dp = str(df_cpu.iloc[6, 1]).lower() == "true"
    icache_present = str(df_cpu.iloc[7, 1]).lower() == "true"
    dcache_present = str(df_cpu.iloc[8, 1]).lower() == "true"
    itcm_present = str(df_cpu.iloc[9, 1]).lower() == "true"
    dtcm_present = str(df_cpu.iloc[10, 1]).lower() == "true"

    cpu = device.Cpu(
        name=name,
        revision=revision,
        endian=endian,
        nvic_prio_bits=nvic_prio_bits,
        vendor_systick_config=vendor_systick_config,
        mpu_present=mpu_present,
        fpu_present=fpu_present,
        fpu_dp=fpu_dp,
        icache_present=icache_present,
        dcache_present=dcache_present,
        itcm_present=itcm_present,
        dtcm_present=dtcm_present,
    )

    return cpu


def get_device_data_from_folder(
    folder_path: str,
) -> device.Device | None:

    folder = Path(folder_path)

    basic_excel_file_path = os.path.join(folder, "BasicInformation.xlsx")
    try:
        df_basic = pandas.read_excel(
            basic_excel_file_path, header=None, engine="openpyxl"
        )
    except Exception as e:
        print(f"[Parse Excel] Open BasicInformation.xlsx FAILED. {e}")
        return None



    name = str(df_basic.iloc[0, 1])
    version = str(df_basic.iloc[1, 1])
    series = str(df_basic.iloc[2, 1])
    vendor = str(df_basic.iloc[3, 1])
    vendor_id = str(df_basic.iloc[4, 1])
    description = str(df_basic.iloc[5, 1])
    address_unit_bits = str(df_basic.iloc[6, 1])
    width = str(df_basic.iloc[7, 1])
    size = str(df_basic.iloc[8, 1])
    reset_value = str(df_basic.iloc[9, 1])
    reset_mask = str(df_basic.iloc[10, 1])

    cpu = get_cpu_from_folder(folder_path)
    peripheral = get_peripherals_from_folder(folder_path)

    if (cpu is not None) and (peripheral is not None):
        device_data = device.Device(
            name=name,
            version=version,
            series=series,
            vendor=vendor,
            vendor_id=vendor_id,
            description=description,
            address_unit_bits=address_unit_bits,
            width=width,
            size=size,
            access="read-write",
            reset_value=reset_value,
            reset_mask=reset_mask,
            cpu=cpu,
            peripherals=peripheral,
        )
        return device_data
    else:
        return None
