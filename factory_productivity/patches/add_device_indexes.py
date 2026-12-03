"""Index productivity links to Factory Device for deletion checks."""


def execute():
    from factory_productivity.install import ensure_device_indexes

    ensure_device_indexes()
