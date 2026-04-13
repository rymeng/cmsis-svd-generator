import device
from lxml import etree


def create_svd(svd_file_path: str):
    svd_lines_list = [
        '<?xml version="1.0" encoding="utf-8"?>',
        '<device schemaVersion="1.1" xmlns:xs="http://www.w3.org/2001/XMLSchema-instance" xs:noNamespaceSchemaLocation="CMSIS-SVD.xsd">',
        "</device>",
        "",
    ]
    svd_content = "\n".join(svd_lines_list)

    try:
        with open(svd_file_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(svd_content)
        return True
    except Exception as e:
        print(f"[Create SVD] Write svd template FAILED. {e}")
        return False


def format_svd(svd_file_path: str):
    parser = etree.XMLParser(remove_blank_text=True)
    svd_tree = etree.parse(svd_file_path, parser)

    device_element = svd_tree.getroot()
    formatted_bytes = etree.tostring(
        device_element,
        pretty_print=True,
        xml_declaration=True,
        encoding="utf-8",
    )
    formatted_string = formatted_bytes.decode("utf-8")

    with open(svd_file_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(formatted_string)


def fill_svd(svd_file_path: str, device_data: device.DeviceData):
    svd_tree = etree.parse(svd_file_path)
    device_element = svd_tree.getroot()

    etree.SubElement(device_element, "name").text = device_data.name

    etree.SubElement(device_element, "version").text = device_data.version

    etree.SubElement(device_element, "series").text = device_data.series

    etree.SubElement(device_element, "vendor").text = device_data.vendor

    etree.SubElement(device_element, "vendorID").text = device_data.vendor_id

    etree.SubElement(device_element, "description").text = (
        device_data.description
    )

    etree.SubElement(device_element, "addressUnitBits").text = str(
        device_data.address_unit_bits
    )

    etree.SubElement(device_element, "width").text = str(device_data.width)

    etree.SubElement(device_element, "size").text = str(device_data.size)

    etree.SubElement(device_element, "access").text = device_data.access

    etree.SubElement(device_element, "resetValue").text = (
        device_data.reset_value
    )

    etree.SubElement(device_element, "resetMask").text = device_data.reset_mask

    cpu_element = etree.SubElement(device_element, "cpu")

    etree.SubElement(cpu_element, "name").text = device_data.cpu.name

    etree.SubElement(cpu_element, "revision").text = device_data.cpu.revision

    etree.SubElement(cpu_element, "endian").text = device_data.cpu.endian

    etree.SubElement(cpu_element, "nvicPrioBits").text = str(
        device_data.cpu.nvic_prio_bits
    )

    etree.SubElement(cpu_element, "vendorSystickConfig").text = str(
        device_data.cpu.vendor_systick_config
    ).lower()

    etree.SubElement(cpu_element, "mpuPresent").text = str(
        device_data.cpu.mpu_present
    ).lower()

    etree.SubElement(cpu_element, "fpuPresent").text = str(
        device_data.cpu.fpu_present
    ).lower()

    etree.SubElement(cpu_element, "fpuDP").text = str(
        device_data.cpu.fpu_dp
    ).lower()

    etree.SubElement(cpu_element, "icachePresent").text = str(
        device_data.cpu.icache_present
    ).lower()

    etree.SubElement(cpu_element, "dcachePresent").text = str(
        device_data.cpu.dcache_present
    ).lower()

    etree.SubElement(cpu_element, "itcmPresent").text = str(
        device_data.cpu.itcm_present
    ).lower()

    etree.SubElement(cpu_element, "dtcmPresent").text = str(
        device_data.cpu.dtcm_present
    ).lower()

    peripherals_element = etree.SubElement(device_element, "peripherals")

    for peripheral in device_data.peripherals.peripheral:
        peripheral_element = etree.SubElement(
            peripherals_element, "peripheral"
        )

        etree.SubElement(peripheral_element, "name").text = peripheral.name

        etree.SubElement(peripheral_element, "groupName").text = (
            peripheral.group_name
        )

        etree.SubElement(peripheral_element, "headerStructName").text = (
            peripheral.header_struct_name
        )

        etree.SubElement(peripheral_element, "baseAddress").text = (
            peripheral.base_address
        )

        etree.SubElement(peripheral_element, "size").text = str(
            peripheral.size
        )

        etree.SubElement(peripheral_element, "description").text = (
            peripheral.description
        )

        address_block_element = etree.SubElement(
            peripheral_element, "addressBlock"
        )

        etree.SubElement(address_block_element, "usage").text = (
            peripheral.address_block.usage
        )

        etree.SubElement(address_block_element, "offset").text = (
            peripheral.address_block.offset
        )

        etree.SubElement(address_block_element, "size").text = (
            peripheral.address_block.size
        )

        registers_element = etree.SubElement(peripheral_element, "registers")

        for register in peripheral.registers.register:
            register_element = etree.SubElement(registers_element, "register")

            etree.SubElement(register_element, "name").text = register.name

            etree.SubElement(register_element, "addressOffset").text = (
                register.address_offset
            )

            etree.SubElement(register_element, "size").text = str(
                register.size
            )

            etree.SubElement(register_element, "access").text = register.access

            if register.alternate_register is not None:
                etree.SubElement(
                    register_element, "alternateRegister"
                ).text = register.alternate_register

            etree.SubElement(register_element, "description").text = (
                register.description
            )

            fields_element = etree.SubElement(register_element, "fields")

            for field in register.fields.field:
                field_element = etree.SubElement(fields_element, "field")

                etree.SubElement(field_element, "name").text = field.name

                etree.SubElement(field_element, "msb").text = str(field.msb)

                etree.SubElement(field_element, "lsb").text = str(field.lsb)

                etree.SubElement(field_element, "access").text = field.access

                etree.SubElement(field_element, "description").text = (
                    field.description
                )

        for cluster in peripheral.registers.cluster:
            cluster_element = etree.SubElement(registers_element, "cluster")

            etree.SubElement(cluster_element, "name").text = cluster.name

            etree.SubElement(cluster_element, "addressOffset").text = (
                cluster.address_offset
            )

            etree.SubElement(cluster_element, "dim").text = str(cluster.dim)

            etree.SubElement(cluster_element, "dimIncrement").text = str(
                cluster.dim_increment
            )

            for register in cluster.register:
                register_element = etree.SubElement(
                    cluster_element, "register"
                )

                etree.SubElement(register_element, "name").text = register.name

                etree.SubElement(register_element, "addressOffset").text = (
                    register.address_offset
                )

                etree.SubElement(register_element, "size").text = str(
                    register.size
                )

                etree.SubElement(register_element, "access").text = (
                    register.access
                )

                if register.alternate_register is not None:
                    etree.SubElement(
                        register_element, "alternateRegister"
                    ).text = register.alternate_register

                etree.SubElement(register_element, "description").text = (
                    register.description
                )

                fields_element = etree.SubElement(register_element, "fields")

                for field in register.fields.field:
                    field_element = etree.SubElement(fields_element, "field")

                    etree.SubElement(field_element, "name").text = field.name

                    etree.SubElement(field_element, "msb").text = str(
                        field.msb
                    )

                    etree.SubElement(field_element, "lsb").text = str(
                        field.lsb
                    )

                    etree.SubElement(field_element, "access").text = (
                        field.access
                    )

                    etree.SubElement(field_element, "description").text = (
                        field.description
                    )

        for interrupt in peripheral.interrupt:
            interrupt_element = etree.SubElement(
                peripheral_element, "interrupt"
            )

            etree.SubElement(interrupt_element, "name").text = interrupt.name

            etree.SubElement(interrupt_element, "value").text = str(
                interrupt.value
            )

            etree.SubElement(interrupt_element, "description").text = (
                interrupt.description
            )

    svd_tree.write(
        svd_file_path,
        encoding="utf-8",
        xml_declaration=True,
        pretty_print=True,
    )
