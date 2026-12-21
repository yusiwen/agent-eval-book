# REVIEW.md — the cold read

The gate checks structure, not argument. This page is for a human (or a second agent)
who did not write the chapter.

## Single chapter — seven checks

1. **The thesis can be falsified.** Does the body give evidence for the sentence at the
   top, or only restate it?
2. **Every number is traceable.** Can each number be pointed at a `facts/numbers.toml`
   key and its `check-numbers.py` recheck — or is it a literal someone typed?
3. **A counter-example is present.** Is there one real failure with its symptom? Without
   it the chapter is an introduction, not a chapter.
4. **The commands were actually run.** Is the quoted output a real transcript? Would the
   chapter still stand if the output were deleted (if yes, why is it there)?
5. **"What this chapter does not prove" is specific.** Does the chapter say what its
   conclusion must not be stretched to? "Further research is needed" is not an answer.
6. **Terms are introduced with their English original** (in the Chinese edition) and
   used as `data/terms.tsv` defines them.
7. **No paragraph can be deleted.** Pick three at random; if removing one leaves the
   reader unharmed, cut it.

## Bilingual checks

1. **Same claim.** The English and Chinese editions argue the same thesis. Examples and
   syntax may differ; the claim may not drift.
2. **No translationese.** English that reads like "This chapter will introduce the
   following points" followed by a list fails.
3. **Same markers, same code.** Both editions carry the same `{{num:key}}` set and
   byte-identical code blocks (the gate catches the second; check the first by eye too).
4. **Same reader.** The English edition does not assume the Chinese one was read.

## Numbers and scope

1. **Scopes travel with numbers.** A literature magnitude arrives with the sentence that
   bounds it (what it is a statement about, where it must not be applied).
2. **Unmeasured is written as unmeasured.** A thing that should have been measured but
   was not says so; silence is a claim too.
3. **One denominator per quantity.** The same quantity in one chapter uses one
   denominator throughout.

## Report format

```
Chapter: NN-slug
Status: outline | draft | review | done
Length: en NNNN words / zh NNNN hanzi (gate's own count)
Changed: one paragraph — what changed and why
WEAK: required. The weakest place in this chapter, and why it is still there.
```

An empty `WEAK` field is not a review.
