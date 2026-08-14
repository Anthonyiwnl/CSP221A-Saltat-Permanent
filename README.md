Fleet Management System

A small object-oriented Python fleet management system for robots.

Features:

- Abstract Robot base class
- CleaningRobot subclass
- DroneRobot subclass
- Battery property with 0-100 clamping
- Custom InsufficientBatteryError
- Polymorphic fleet reporting
- Safe task execution using try/except/else/finally
- Logging decorator using functools.wraps
- Alternative constructor using from_config()
- Mutable class attribute demonstration