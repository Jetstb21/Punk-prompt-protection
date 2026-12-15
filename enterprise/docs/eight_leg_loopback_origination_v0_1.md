# GRECO Armour 8-Leg Loopback Origination v0.1

## Purpose

Define nod agreement as a closed-loop return proof.

The nod is valid only when the 8-leg evaluation returns to origination from a GRECO center-derived value without desync.

## 8-Leg Evaluation

SLOT_0 = raw prompt / request peak  
SLOT_1 = LLM semantic reading  
SLOT_2 = GRECO center-derived value  
SLOT_3 = dictionary / definition reading  
SLOT_4 = equal-opposite comparison  
SLOT_5 = density / material collector  
SLOT_6 = Green Zone authority gate  
SLOT_7 = loopback to origin / ledger close  

## Rule

If SLOT_7 returns cleanly to origin:

NOD = TRUE

If SLOT_7 misses origin, contradicts, desyncs, or fails to close ledger:

NOD = FALSE

Then return:
- SNAP_RESET
- RELOOP
- BLOCK
- HUMAN_REVIEW

## Security Meaning

A prompt cannot approve itself.
A model interpretation cannot approve itself.
A GRECO route cannot approve alone.

Only synchronized dual approval can close the gate.
