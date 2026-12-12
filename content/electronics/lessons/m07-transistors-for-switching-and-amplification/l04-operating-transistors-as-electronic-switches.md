# Operating Transistors as Electronic Switches

Imagine you are standing in front of a light switch in your home. When you flip it up, the light turns on instantly. When you flip it down, it turns off. You are likely used to this mechanical action, where a physical metal contact moves to complete or break a circuit. But what if you wanted to switch that light thousands of times per second, or trigger it using nothing but a tiny pulse of electricity? You would need a device that can switch states without any moving parts. This is where the transistor shines as an electronic switch.

In our previous lesson, we explored the fundamentals of field-effect transistors, noting how they act as voltage-controlled devices. While we often think of transistors as tools for amplifying weak signals, their most common role in modern computing is as a high-speed switch. To understand how this works, we focus on two extreme operating states. For the bipolar junction transistor, we call these states cutoff and saturation. For the field-effect transistor, we use cutoff and the triode, or ohmic, region.

Let us start with the cutoff state. In this mode, the transistor acts just like an open switch. The control terminal—the gate in a field-effect transistor or the base in a bipolar junction transistor—receives no signal or a signal too weak to activate the device. Because the internal path for current is effectively blocked, no electricity can flow through the main load circuit. If you had a light bulb connected to the output of this transistor, the bulb would remain dark. The device is essentially an insulator, preventing any current from reaching the load.

Now, consider what happens when we push the transistor into its fully-on state. For a bipolar junction transistor, we call this saturation. Here, we apply a strong control signal to the base. This forces both internal junctions into a forward-biased condition, allowing maximum current to flow. The voltage drop across the transistor becomes very small, typically around two-tenths of a volt, meaning almost all the energy from your power supply is delivered directly to the load.

For a field-effect transistor, the fully-on state is the triode region. When the gate voltage is sufficiently higher than the threshold voltage, the device creates a low-resistance channel between the drain and the source. In this state, the transistor acts like a closed switch, allowing current to flow freely. We avoid the saturation region for field-effect transistors when switching, because in that mode, the device acts as a constant-current source rather than a simple low-resistance path.

To see this in practice, imagine a simple circuit with a five-volt power supply, a transistor, and a small motor. If the control signal is at zero volts, the transistor is in cutoff. The motor is off, and the circuit is effectively dead. If we suddenly jump the control signal to five volts, the transistor enters its fully-on state. It conducts fully, and the motor begins to spin. By toggling the control signal between zero and five volts, we can turn the motor on and off with perfect precision and incredible speed.

This transition between states is where the real power of digital electronics lies. We do not usually operate the transistor in the middle regions where it is only partially conducting, as that would generate unnecessary heat. Instead, we drive it hard into its fully-on state or push it firmly into cutoff. By doing this, we minimize energy loss within the transistor itself, which is why your computer processor can perform billions of operations without overheating. The transistor is either fully open or fully closed, and it moves between these states almost instantaneously.

It is important to remember that while we are discussing these devices in a controlled, low-voltage educational environment, real-world power systems are far more complex. Never attempt to experiment with high-voltage mains electricity or household wall power, as this requires specialized training and strictly regulated safety protocols. Always consult a qualified professional for work involving high-voltage equipment. Stick to low-voltage batteries and power supplies when building your own experimental switching circuits.

When we move from simple switching, we enter the world of linear control. While a switch only cares about being fully on or fully off, other applications require the transistor to act as a delicate valve. We can hold the transistor in that middle region, allowing us to control the exact amount of current that flows through the load. In our next lesson, we will explore how we can operate transistors as linear amplifiers to achieve this level of precise signal control.

## Key ideas

- A transistor acting as a switch operates in two primary states: cutoff for off, and a fully-on state for on.
- In the cutoff state, the transistor acts as an open circuit, blocking current flow to the load.
- For bipolar junction transistors, the fully-on state is called saturation, while for field-effect transistors, it is the triode or ohmic region.
- By toggling the control signal between these two states, transistors act as high-speed switches for digital logic and power control.
- Operating transistors strictly between these two states minimizes heat dissipation, making the device highly efficient.
