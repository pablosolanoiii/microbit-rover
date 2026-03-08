# Micro:bit Radio Controlled Rover

This project implements a radio-controlled rover using two BBC micro:bit boards.  
One micro:bit functions as a transmitter (controller) while the second acts as the rover controller (receiver).

The transmitter reads button inputs and sends commands over the micro:bit radio network. The rover receives these commands, decodes them, and controls motors and lights through an I²C motor controller.

---

# System Architecture

The rover system is divided into two embedded programs.

## Transmitter (Controller)

The transmitter reads button inputs and converts them into command packets sent over the micro:bit radio interface.

Responsibilities:

- Read digital inputs from controller buttons
- Assemble command strings
- Transmit commands over radio channel 57
- Control speed selection
- Send special movement commands

The transmitter continuously scans input pins and assembles commands such as forward, reverse, left, right, and speed before sending them to the rover.

---

## Receiver (Rover Controller)

The rover receives commands via radio and converts them into motor and lighting control signals.

Responsibilities:

- Receive radio messages
- Parse command tokens
- Control motor direction and speed
- Control rover lighting
- Execute autonomous movement routines

The receiver uses a command tokenizer implemented in `configureCart()` which converts command strings into bytearray packets used to control motors and LEDs through I²C communication.

---

# Command Protocol

Commands are encoded using a 5-character string.

| Bit | Meaning |
|----|----|
| 1 | Forward |
| 2 | Reverse |
| 3 | Left |
| 4 | Right |
| 5 | Speed |

Example command:

```
10001
```

Meaning:

```
Forward movement at medium speed
```

Speed values:

| Value | Speed |
|----|----|
| 0 | Slow |
| 1 | Medium |
| 2 | Fast |

---

# Special Commands

The rover supports additional movement routines.

| Command | Behavior |
|----|----|
| SQUARE | Drives rover in a square path |
| TRIANGLE | Drives rover in a triangular path |
| SPIRAL | Expanding spiral pattern with lighting effects |

These routines demonstrate timed movement sequences and coordinated motor control.

---

# Hardware Design

The transmitter uses push buttons connected to digital input pins on the micro:bit.

Each button is wired using a pull-down resistor configuration.

When the button is pressed:

- the input pin reads HIGH

When the button is released:

- the resistor pulls the pin LOW

---

# Button Mapping

| Function | Pin |
|------|------|
| Forward | P8 |
| Reverse | P2 |
| Left | P4 |
| Right | P6 |
| Send | P5 |
| Speed | P0 |
| Square | P1 |
| Triangle | P3 |
| Spiral | P7 |

---

# Notable Implementation Details

## Command Tokenizer

The rover uses a simple command tokenizer that interprets received command strings and converts them into motor and lighting control packets.

This approach mirrors common embedded systems design patterns where compact command messages are decoded into hardware control signals.

## Error Handling

The rover detects invalid commands and places the rover into a safe idle state while displaying a warning indicator on the micro:bit display.

## Byte-Level Motor Control

Motor control commands are implemented using byte arrays which are transmitted over I²C to the rover motor controller.

This provides precise control over:

- motor direction
- motor speed
- LED colors

---

# Technologies Used

Programming / Embedded Development

- MicroPython
- BBC micro:bit
- Radio communication
- I²C device control

Development Tools

- Mu Editor
- VS Code
- Git / GitHub

---

# Documentation

System design diagrams are included in the project documentation.

These include:

- button wiring diagrams
- transmitter logic flowchart
- receiver logic flowchart
- rover control flow

---

# Future Improvements

Possible improvements for the system include:

- rewriting control firmware in a lower-level language (C/C++)
- using professional circuit design software (KiCad or Altium) for hardware documentation
- implementing more robust command validation
- expanding movement routines and control logic
- improving power efficiency of button circuits

---

# Project Purpose

This project explores core embedded systems concepts including hardware input design, command encoding, wireless communication, and low-level device control.

It also serves as an introduction to structured firmware development and embedded system architecture.
