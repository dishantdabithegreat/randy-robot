# RANDY — Compact Intelligent Robot (Webots.cloud)

A cloud-runnable Webots demo of a compact humanoid-inspired mobile robot.

## Included
- Compact wheeled robot body with head/face
- Differential-drive motors
- Three distance sensors
- Python obstacle-avoidance controller
- Small arena with test obstacles

## Deploy to webots.cloud
1. Create a **public GitHub repository** and upload this folder's contents.
2. Open https://webots.cloud/simulation
3. Choose **Add a new simulation**.
4. Enter the GitHub repository's world file URL:
   `https://github.com/YOUR-USERNAME/YOUR-REPO/blob/main/worlds/randy_world.wbt`
5. Register/run the simulation.

The cloud platform runs a Webots simulation from a GitHub repository containing world/controller files and setup files. See the official guide: https://cyberbotics.com/doc/guide/webots-cloud

## Current capabilities and limitations
This is a working starter simulation project, not a finished general-purpose humanoid.
It simulates mobile movement and reactive obstacle avoidance. It does not yet implement bipedal walking, natural speech, regional-language conversation, computer vision, or vehicle driving. Those require separate models/services and integration. No real vehicle control is included.
