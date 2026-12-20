# please compile your host kernel without CONFIG_STRICT_DEVMEM (or figure out how to read guest physical memory with gdb or smth instead)

f = open("/dev/mem", "rb")

def read_phys_mem(addr, length):
    f.seek(addr)
    return f.read(length) # getting permission errors? check CONFIG_STRICT_DEVMEM is disabled.
