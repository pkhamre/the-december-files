# Case #11 — Official solution

The creation step committed the cache bytes to an earlier image layer. The later layer hides the file in the merged filesystem; it does not rewrite the earlier layer. Image history is the evidence that distinguishes “not visible” from “not stored.”

Create, use and remove the transient file in one `RUN` step so it is absent from that step’s final filesystem changes. A multi-stage build is another option when intermediate outputs should stay out of the final image. For credentials, use build secrets instead; deleting a secret later does not remove it from an earlier layer.

[Back to the case and evidence](README.md#evidence)
