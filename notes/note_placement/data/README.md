# Four data files behind the lobster theorems

Lists of labelled small lobsters that three of our checks read (numbers only; 33,906,289 bytes together). They are here because no check of
the repository remakes them: three have a documented program that has not been rerun, one (`deg3/readerB_labels.gz`) has no script. What each file is,
which check reads it and how it was made: [`DEPOSIT.md`](../DEPOSIT.md). Licence: CC BY 4.0, as for the rest of the data ([`LICENSE.md`](../../../LICENSE.md)).

Compare with the recorded fingerprints: `cd notes/note_placement/data && sha256sum --ignore-missing -c ../DEPOSIT.sha256`

Run the check of README §43.4 (Statement D) from the repository alone:

```sh
SCRATCH_DIR=$PWD/notes/note_placement/data tools/check_all.sh quick t3b
```

Added 29 Dec 2026 at the author's request, until they are deposited with a DOI. If they make the repository slow or costly, they move there sooner.
