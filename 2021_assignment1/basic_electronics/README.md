# Basic Electronics — 2021

Assignment 1, Basic Electronics level. Two combinational-logic problems, each built and
simulated in Multisim, with a screen recording of every case.

Both circuits were originally hosted on Multisim Live. Those share links no longer
resolve, so the recordings below are the surviving evidence of the work. The truth table
and Boolean algebra write-up was submitted as a separate PDF and is summarised here.

## Problem 1 — Two-Floor Elevator

> Build the logic of a two-floor elevator and simulate the circuit, satisfying:
> - the elevator moves only when the door is closed;
> - the elevator has one sensor reporting the floor it is on (0 and 1) and a button
>   telling which floor to go to (0 and 1);
> - if the button is pressed on the floor the elevator is already on, return 0;
> - a master switch used by the technician stops the elevator irrespective of the other
>   conditions, with default state 0 (does not stop the elevator).

Inputs: door sensor `D` (closed = 1), current-floor sensor `F`, target-floor button `B`,
technician master switch `M`. The elevator moves when `D · (F ⊕ B) · ¬M`, which is zero
when the requested floor equals the current floor and zero when the master switch is up.

*Bonus attempted:* the whole circuit from one kind of gate.

![Elevator simulation](media/problem_1_elevator_sim.gif)

Full recording: [`problem_1_elevator_sim.mp4`](problem_1_elevator_sim.mp4)

## Problem 2 — Chemical Plant Warning System

> A plant needs a microcontroller-driven system to warn of critical conditions in one of
> its chemical tanks. The tank has sensors monitoring Temperature (T), Pressure (P),
> Fluid Level (F) and Weight (W). Find the minimum threshold-logic realisation that
> notifies the microcontroller (logic high) when any of the following arises:
> - high fluid level and high weight, other parameters low;
> - low temperature, low fluid level, high pressure, high weight;
> - only low temperature, other parameters high;
> - high temperature, high fluid level, other parameters low;
> - low fluid level, low weight, other parameters high;
> - only low weight, other parameters high.

Each of the six conditions is a minterm over the four sensors, so the outputs are OR-ed
together and then reduced to a minimal sum of products.

*Bonus attempted:* the whole circuit from a single kind of gate.

![Chemical plant warning simulation](media/problem_2_chemical_plant_sim.gif)

Full recording: [`problem_2_chemical_plant_sim.mp4`](problem_2_chemical_plant_sim.mp4)

## Note on the Multisim links

The two circuits were built and shared on Multisim Live, and those share URLs are no
longer resolving — the hosted circuits appear to have been taken down or made private at
the provider's end. The screen recordings here are the authoritative record of the
simulations: both were captured with all cases exercised, as the assignment required.
