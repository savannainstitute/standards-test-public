# standards-test-public

A test repository of the Savanna Institute's standards check. It holds a small pipeline that counts
the lines of text files, and it is deleted when its trials are read.

## Run it

```text
conda env create --file environment.yml
conda run --name tally pytest
conda run --name tally tally count --inputs data/inputs --outputs data/outputs
```
