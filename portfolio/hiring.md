# Should a hiring tool analyse video?

**A joint AI ethics case study by Priya Bhayani and Anjali Singh**

Our UCD project examined automated hiring through a case study of HireVue. We used the following hypothetical example to explain our design decision. It does not describe the current behaviour of any commercial product.

## The decision

Imagine two applicants with the same qualifications and equally strong written answers. One looks at the camera throughout an interview. The other looks away while thinking. Should that difference change either applicant’s score?

We chose to exclude video analysis. In my individual reflection, I challenged a justification based only on the possibility of inaccurate or biased predictions. If higher accuracy resolved that objection, the same argument could permit video analysis tomorrow. I argued that the more fundamental question is whether the assessment should use those signals at all.

## How to check the design

1. Hold the job criteria and relevant responses constant.
2. Vary only the availability or contents of a video.
3. Check that the assessment neither uses video-derived features nor changes the decision. Inspect the inputs as well as the final scores.

Equal scores alone cannot show whether a system processed a signal it should have excluded. This is a proposed review procedure, independent of production hiring systems.

[Return to the portfolio](README.md)
