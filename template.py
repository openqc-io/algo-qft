"""Auto-generated template for qft.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// 4-qubit Quantum Fourier Transform\nqreg q[4];\ncreg c[4];\n// QFT butterfly pattern\nh q[0];\ncu1(1.5707963267948966) q[1],q[0];\ncu1(0.7853981633974483) q[2],q[0];\ncu1(0.3926990816987242) q[3],q[0];\nh q[1];\ncu1(1.5707963267948966) q[2],q[1];\ncu1(0.7853981633974483) q[3],q[1];\nh q[2];\ncu1(1.5707963267948966) q[3],q[2];\nh q[3];\n// Bit-reversal: swap to restore natural qubit order\nswap q[0],q[3];\nswap q[1],q[2];\nmeasure q[0] -> c[0];\nmeasure q[1] -> c[1];\nmeasure q[2] -> c[2];\nmeasure q[3] -> c[3];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
