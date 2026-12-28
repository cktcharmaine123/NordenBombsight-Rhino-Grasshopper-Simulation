# Rhino Grasshopper NordenBombsight Simulation

A live dynamic visualization of the Norden bombsight's core sighting geometry, connecting a simplified Rhino 8 3D model to a Grasshopper definition built with Kangaroo 2 and Python 3.

The definition calculates the ballistic pitch angle from airspeed and release altitude, while location presets automatically supply local WGS84 gravity, Coriolis parameter, magnetic declination, and optional elevation data. A lightweight Kangaroo 2 hinge rig solves the motion dynamically and transfers the solved angle to the 3D sight head. Because the simplified external housing would collide at full physical angles, the true pitch is remapped into a collision-safe visual range while a live dashboard reports the real mathematical values.

Built as both a historical visualization and a transferable exercise in proxy-rig dynamic simulation.
