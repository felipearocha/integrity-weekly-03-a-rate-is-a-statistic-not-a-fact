# The Spool Is in the Scrapyard. Its CMLs Are Still Due.

Tuesday 2026-12-01

![The Spool Is in the Scrapyard. Its CMLs Are Still Due.](../media/172_spool_in_the_scrapyard.png)

The spool was cut out during a tie-in two years ago. Its three CMLs are still in the register, and the new pipe has none.

A common case. A project reroutes 12 m of 4 inch line around a new exchanger and replaces it with 6 inch. The P&ID goes to revision 7. The thickness database keeps describing revision 6.

Nothing breaks on the day. At the next survey the technician cannot find three CMLs and marks them inaccessible. The new spool, in the same service and now with two extra elbows, is never read because it does not exist in the system. The circuit's remaining life is calculated from pipe that is no longer there.

API 570 4.3.1.3 makes the inspection group part of the change: "The inspection group shall be involved in the approval process for changes that may affect piping integrity." The same clause expects the inspection plan and records to be updated for those changes. In practice the MOC closes when the drawing is issued, and the register is nobody's action item.

This is one of the less glamorous things I have been automating around P&IDs. The same extraction runs on the old and the new revision of a sheet, and the output is a short list of differences per line: added, removed, renumbered, changed in size or class.

The image shows the work process around that list. Every difference gets a disposition from a person. New line: circuit and CMLs. Removed line: CMLs archived with their history. Renumbered: history carried across. Size or class change: required thickness checked again.

A drawing comparison cannot see the field. A like for like spool in a different schedule changes no drawing. That still takes a walkdown.

One check for this week: take the last five piping MOCs in one unit and look for their lines in the CML register.

How does a piping change reach your CML register today?

## Requirements quoted

> "The inspection group shall be involved in the approval process for changes that may affect piping integrity."
>
> API 570, 4.3.1.3

## Note

Reference: API 570, 4th Edition (2016), 4.3.1.3 MOC. The flow on the image is a work process, not a code requirement, and the case is illustrative.
