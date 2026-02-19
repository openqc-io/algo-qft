OPENQASM 2.0;
include "qelib1.inc";
// 4-qubit Quantum Fourier Transform
qreg q[4];
creg c[4];
// QFT butterfly pattern
h q[0];
cu1(1.5707963267948966) q[1],q[0];
cu1(0.7853981633974483) q[2],q[0];
cu1(0.3926990816987242) q[3],q[0];
h q[1];
cu1(1.5707963267948966) q[2],q[1];
cu1(0.7853981633974483) q[3],q[1];
h q[2];
cu1(1.5707963267948966) q[3],q[2];
h q[3];
// Bit-reversal: swap to restore natural qubit order
swap q[0],q[3];
swap q[1],q[2];
measure q[0] -> c[0];
measure q[1] -> c[1];
measure q[2] -> c[2];
measure q[3] -> c[3];
