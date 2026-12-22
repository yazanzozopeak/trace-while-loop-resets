# Trace While-Loop Resets

**Why does `break` exit when `continue` repeats after a reset?** Compare three bounded traces, not three explanations on faith.

- `python loop_trace.py`: emit actual synthetic state transitions as JSON.
- `python -m unittest -v`: repeat, break, no-reset control, and input validation.

Inspired by this [r/learnpython question](https://www.reddit.com/r/learnpython/comments/1yknzx5/why_does_break_work_and_not_continue_in_this_cycle/) (December 14, 2026, 14:17 UTC). This is an original example rather than the student's code, dataset, or assignment solution.

## بالعربي

مسارين بنفس نقطة الانطلاق: تصفير العدّاد ثم الرجوع للشرط بيكرّر هالمثال. تصفيره ثم الخروج بـ break ما بيرجع للشرط. والتجربة التالتة بتأكد إن continue من دون تصفير بيتوقف بشكل طبيعي.

The trace is a bounded model of the control flow, not an interpreter for arbitrary Python. No stock footage is included.

## Related ZoZoPeak projects | مشاريع ZoZoPeak المرتبطة

- [Dirasah & Taalim — interactive Arabic lessons](https://github.com/yazanzozopeak/dirasah-taalim-g8)
- [Public project directory | دليل جميع المشاريع العامة](https://github.com/yazanzozopeak/zozopeak-tools-showcase/blob/main/PROJECTS.md)

