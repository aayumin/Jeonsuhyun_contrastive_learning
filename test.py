#!/usr/bin/env python3
from trac_ik_python.trac_ik import IK
import numpy as np

def test_ik_for_arm(arm_name, base_link, tip_link, target_pos, target_quat):
    print(f"\n=== Testing IK for {arm_name} ===")
    ik = IK(base_link, tip_link)

    n_joints = ik.number_of_joints
    print(f"{arm_name}: solver has {n_joints} joints")

    seed = [0.0] * n_joints
    sol = ik.get_ik(seed, *target_pos, *target_quat)

    if sol:
        print(f"{arm_name} solution: {np.round(sol, 3)}")
    else:
        print(f"{arm_name} → no solution found!")

if __name__ == "__main__":
    # Example target poses for each arm
    pos_right = [0.5, -0.2, 0.4]
    quat_right = [0, 0, 0, 1]   # identity quaternion

    pos_left = [0.5,  0.2, 0.4]
    quat_left = [0, 0, 0, 1]

    # Right arm (panda_1)
    test_ik_for_arm("panda_1_arm", "panda_1_link0", "panda_1_link8", pos_right, quat_right)

    # Left arm (panda_2)
    test_ik_for_arm("panda_2_arm", "panda_2_link0", "panda_2_link8", pos_left, quat_left)
