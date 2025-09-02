source ~/.bashrc
source ~/catkin_ws/devel/setup.bash
source ~/ros38-venv/bin/activate

#python ~/contrastive_learning/scripts/object_pose_ik.py
PYTHONFAULTHANDLER=1 python ~/contrastive_learning/scripts/object_pose_ik.py --display
