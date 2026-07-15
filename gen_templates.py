import os
import shutil

MASTER = "aapg_test1.yaml"
OUTDIR = "templates"

os.makedirs(OUTDIR, exist_ok=True)

templates = {
    "int_compute": {
        "rel_rv32i.compute":100,
        "rel_rv64i.compute":100,
    },

    "control": {
        "rel_rv32i.ctrl":100,
    },

    "load_store": {
        "rel_rv32i.data":100,
        "rel_rv64i.data":100,
    },

    "fence": {
        "rel_rv32i.fence":100,
    },

    "multiply": {
        "rel_rv32m":100,
        "rel_rv64m":100,
    },

    "atomic": {
        "rel_rv32a":100,
        "rel_rv64a":100,
    },

    "float_single": {
        "rel_rv32f":100,
        "rel_rv64f":100,
    },

    "float_double": {
        "rel_rv32d":100,
        "rel_rv64d":100,
    },

    "compressed_compute": {
        "rel_rvc.compute":100,
    },

    "compressed_control": {
        "rel_rvc.ctrl":100,
    },

    "compressed_data": {
        "rel_rvc.data":100,
        "rel_rv64c.data":100,
    },

    "compressed_stack": {
        "rel_rvc.sp":100,
    },

    "compressed_float": {
        "rel_rvc.fdata":100,
    },

    "rv64_compute": {
        "rel_rv64i.compute":100,
    },

    "mixed": {
        "rel_sys":10,
        "rel_sys.csr":10,
        "rel_rv32i.ctrl":10,
        "rel_rv32i.compute":10,
        "rel_rv32i.data":10,
        "rel_rv32i.fence":10,
        "rel_rv64i.compute":10,
        "rel_rv64i.data":10,
        "rel_rv32m":10,
        "rel_rv64m":10,
        "rel_rv32a":10,
        "rel_rv64a":10,
        "rel_rv32f":10,
        "rel_rv64f":10,
        "rel_rv32d":10,
        "rel_rv64d":10,
        "rel_rvc.ctrl":10,
        "rel_rvc.compute":10,
        "rel_rvc.sp":10,
        "rel_rvc.data":10,
        "rel_rvc.fdata":10,
        "rel_rv64c.compute":10,
        "rel_rv64c.data":10,
    }
}

with open(MASTER, "r") as f:
    master = f.readlines()

start = None
end = None

for i, line in enumerate(master):
    if line.startswith("isa-instruction-distribution:"):
        start = i
    elif start is not None and line.startswith("float-rounding:"):
        end = i
        break

if start is None or end is None:
    raise Exception("Couldn't locate instruction distribution block!")

ALL_KEYS = [
    "rel_sys",
    "rel_sys.csr",
    "rel_rv32i.ctrl",
    "rel_rv32i.compute",
    "rel_rv32i.data",
    "rel_rv32i.fence",
    "rel_rv64i.compute",
    "rel_rv64i.data",
    "rel_rv32m",
    "rel_rv64m",
    "rel_rv32a",
    "rel_rv64a",
    "rel_rv32f",
    "rel_rv64f",
    "rel_rv32d",
    "rel_rv64d",
    "rel_rvc.ctrl",
    "rel_rvc.compute",
    "rel_rvc.sp",
    "rel_rvc.data",
    "rel_rvc.fdata",
    "rel_rv32c.compute",
    "rel_rv32c.ctrl",
    "rel_rv32c.fdata",
    "rel_rv64c.compute",
    "rel_rv64c.data"
]

for name, enabled in templates.items():

    block = ["isa-instruction-distribution:\n"]

    for key in ALL_KEYS:
        value = enabled.get(key, 0)
        block.append(f"  {key}: {value}\n")

    newfile = master[:start] + block + master[end:]

    outfile = os.path.join(OUTDIR, name + ".yaml")

    with open(outfile, "w") as f:
        f.writelines(newfile)

    print(f"Generated {outfile}")

print("\nDone.")
