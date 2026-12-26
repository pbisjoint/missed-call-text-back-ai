# Controller V2 (26 Dec). Candidate, NOT yet run on Windows.
File: JUNO_V2.py, SHA256 be0490e9a74169b6187d7b66d53bf523b1c8530be9dcf3d39a1b43b06ce8730b
Keep the old controller. Put this next to it in 00_START_HERE.

Changed (exact edits in changes_v2.py): programs found on the child PATH; selftest runs in the engine folder; voice or selftest failure no longer blocks the edit lane; all CPU cores; disk gate 6 GiB for Shorts (was 20, more than the PC has free); a crashed Short resumes; edit fix, owner song flags and per-job folders Jobs/<name>/Footage and Music; no sleep while a job runs; no click-to-freeze; --doctor lists problems at once.

Tested on Linux only (test_v2.py): compile, resource bundle hash, PATH lookup, command parsing, resume after a crash.
Not tested: anything on Windows, a real render, the edit flags against auto.py, sleep and console settings.
RUN.py readiness still says Shorts need 20 GiB; that file is the owner's and is unchanged.

## Acceptance on the PC (in this order; report each with the log)
1. python JUNO_V2.py --doctor
2. python JUNO_V2.py  (bootstrap must finish)
3. One real job per lane: ashen, shoebilly, edit, minecraft. No upload.
4. During one Short, stop the program mid-render, start it, run the same command: it must resume.
Fix whatever fails in a new file, add a test for it, and repeat from step 1.
