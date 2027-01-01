\# Vortex - Serial \& ACK Protocol



Version: 1.0 (Draft)

Responsible: Majd and Malak



\## 1. Communication



USB Serial communication between the computer and ESP32.



\## 2. Message Format



seq|command|args



Example:

42|LOCK|



\## 3. Commands



| Command | Description |

|---|---|

| HB | Check the connection |

| LOCK | Lock the drawer |

| UNLOCK | Unlock after authorization |

| ARM | Enable lift detection |

| DISARM | Disable lift detection |

| TARE | Calibrate the weight reference |

| LED | Change LED color |



\## 4. Responses



ACK:42

The request was accepted.



NACK:42:BUSY

The request was rejected because the controller is busy.



\## 5. Hardware Events



EVT:LIFT

EVT:TAMPER

EVT:HB\_LOST

EVT:DRAWER\_OPEN



\## 6. Communication Rules



\- The response ID must match the request ID.

\- Proposed ACK timeout: 500 ms.

\- Maximum retries: 2.

\- Heartbeat interval: 1 second.

\- Heartbeat loss threshold: 3 seconds.

\- Duplicate requests must not repeat physical actions.

\- ACK confirms acceptance, not physical lock status.

