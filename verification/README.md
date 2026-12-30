# Reproduce the finite checks

Use Python 3.11 or later from the repository root. The script uses the standard library.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## Two bags

Run `python3 verification/check_bag_rate.py` from the repository root. The [program](check_bag_rate.py) enumerates Littlewood–Richardson tableaux for a branching stress test at n = 6 and t = 3. The two squared sums are 8 and 32. The paired list has 63 entries before removing any zero maps. The upper bound on the largest eigenvalue is 12/64.

For the [one-eighth loss bound](../science/two-bags.md#from-the-channel-to-the-payload), the program computes partition counts with Euler's pentagonal recurrence and checks the fourth power of the error bound using integers.

| Packets per bag | Deletions | Logical qubits | Certified infidelity at most |
| ---: | ---: | ---: | ---: |
| 3072 | 384 | 307 | 2⁻²⁴ |
| 4096 | 512 | 409 | 2⁻⁸⁷ |

These are upper bounds for a code proved to exist. The program does not construct that code.
