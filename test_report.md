# KL University FAQ Chatbot – Test Report

## Testing Summary

The chatbot was tested using factual, paraphrased, campus-specific, and out-of-dataset questions.

| Test No. | Test Case | Expected Result | Status |
|---|---|---|---|
| 1 | List all UG and PG programs | Campus-wise program list | PASS |
| 2 | UG programs at Vijayawada | Correct UG programs | PASS |
| 3 | PG programs at Aziznagar | MBA | PASS |
| 4 | UG and PG programs at Bowrampet | Correct campus programs | PASS |
| 5 | Online admission process and fee | Admission portal and Rs. 1,000 fee | PASS |
| 6 | BTech CSE semester fee | Rs. 1,47,500 | PASS |
| 7 | MBA eligibility | Correct eligibility details | PASS |
| 8 | Capital of Japan | Exact out-of-dataset response | PASS |
| 9 | Main campus location | Vaddeswaram, Guntur District, Andhra Pradesh | PASS |
| 10 | Placement opportunities | Relevant placement information | PASS |
| 11 | Paraphrased admission question | Correct admission information | PASS |
| 12 | Paraphrased fee question | Rs. 1,47,500 per semester | PASS |
| 13 | Hostel facilities | Relevant hostel information | PASS |
| 14 | Paraphrased out-of-dataset question | Exact refusal response | PASS |

## Expected Out-of-Dataset Response

"I could not find this information in the provided dataset."

## Conclusion

The KL University FAQ Chatbot successfully retrieved relevant information from the FAQ dataset and generated context-based responses for the tested questions. It also handled paraphrased questions and unrelated questions appropriately.