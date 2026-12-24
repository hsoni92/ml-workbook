# Analytics for Retail Management

Crisp Feynman-style notes per teaching week, built from official class notes
and video transcript PDFs.

**Revision:** [Mind map](mind-map.md).

**Exam preparation:** [Official sample questions](sample-paper-official.md) · [Week-by-week exam notes](#exam-notes).

**Sources:** [transcriptions/raw/](transcriptions/raw/) (weekly `ARM_WN_Transcripts.pdf`
and `ARM Week N` / `ARM_WeekN_Class_Notes` PDFs). Organized output:
[transcriptions/week-NN/](transcriptions/).

Regenerate transcriptions and formatted class notes:

```bash
python3 scripts/organize-arm-transcription-raw.py
```

Reformat class notes only:

```bash
PYTHONPATH=scripts python3 scripts/arm_class_notes_md.py
```

## How the course flows

The course has two halves that share one idea: a retailer succeeds by matching what it sells, how it runs and what it charges to what customers want, and then checking with evidence that the match is working.

The management half (weeks 1 to 7) explains how a retailer works. It starts with what retailing is and who the buyer is (week 1), moves to strategy, finance and location (week 2), then to the goods on the shelf (week 3), the people who run the store (week 4), the running of the store itself (week 5) and the messages sent to customers (week 6). Week 7 pulls these decisions together into one plan-measure-audit loop.

The analytics half (weeks 8 to 13) supplies the numbers for that loop. Week 8 covers data and Excel charts. Weeks 9 to 11 use data to decide where to put effort and space (week 9), how much to stock (week 10) and what to charge (week 11). Weeks 12 and 13 look at the customer: what each customer is worth over time (week 12) and what a whole retailer is worth as a result (week 13).

Each weekly note opens by saying how it follows from the previous week, so reading them in order works best. The [mind map](mind-map.md) gives the whole story on one page.

## Weekly notes

| Week | Note |
| --- | --- |
| 1 | [Introduction to Retailing](week-01/01-introduction-to-retailing-notes.md) |
| 2 | [Retailing Strategy](week-02/01-retailing-strategy-notes.md) |
| 3 | [Merchandise and Inventory](week-03/01-merchandise-and-inventory-notes.md) |
| 4 | [Human Resources and Managing the Store](week-04/01-human-resources-and-managing-the-store-notes.md) |
| 5 | [Store Management](week-05/01-store-management-notes.md) |
| 6 | [Communicating with the Customer](week-06/01-communicating-with-the-customer-notes.md) |
| 7 | [Integrating and Controlling Retail Strategy](week-07/01-integrating-and-controlling-retail-strategy-notes.md) |
| 8 | [Introduction to Retail Analytics](week-08/01-introduction-to-retail-analytics-notes.md) |
| 9 | [Retail Analytics and Resource Allocation](week-09/01-retail-analytics-and-resource-allocation-notes.md) |
| 10 | [Forecasting Sales](week-10/01-forecasting-sales-notes.md) |
| 11 | [Retail Pricing Analytics](week-11/01-retail-pricing-analytics-notes.md) |
| 12 | [Managing Customer Base and Customer Value](week-12/01-managing-customer-base-and-customer-value-notes.md) |
| 13 | [Retail Valuation](week-13/01-retail-valuation-notes.md) |

## Exam notes

Concise, exam-oriented revision notes are provided alongside the detailed weekly notes. Each file includes learning objectives, key concepts, essential formulas/frameworks, worked examples, scenario prompts, model answers, common traps and quick-recall cues. The structure follows the official sample paper's applied, case-based style; it is a revision aid, not a prediction of the actual exam.

| Week | Exam notes |
| --- | --- |
| 1 | [Introduction to Retailing — exam notes](week-01/exam-notes.md) |
| 2 | [Retailing Strategy — exam notes](week-02/exam-notes.md) |
| 3 | [Merchandise and Inventory — exam notes](week-03/exam-notes.md) |
| 4 | [Human Resources and Managing the Store — exam notes](week-04/exam-notes.md) |
| 5 | [Store Management — exam notes](week-05/exam-notes.md) |
| 6 | [Communicating with the Customer — exam notes](week-06/exam-notes.md) |
| 7 | [Integrating and Controlling Retail Strategy — exam notes](week-07/exam-notes.md) |
| 8 | [Introduction to Retail Analytics — exam notes](week-08/exam-notes.md) |
| 9 | [Retail Analytics and Resource Allocation — exam notes](week-09/exam-notes.md) |
| 10 | [Forecasting Sales — exam notes](week-10/exam-notes.md) |
| 11 | [Retail Pricing Analytics — exam notes](week-11/exam-notes.md) |
| 12 | [Managing Customer Base and Customer Value — exam notes](week-12/exam-notes.md) |
| 13 | [Retail Valuation — exam notes](week-13/exam-notes.md) |
