# E-bike governance in Guangzhou

Completed semester project for CISC7204 Data Science and Data Visualization, Class A, Team 02. This public case study documents two findings from the team's final archive.

## Research question

What governance concerns and incidents appear in Guangzhou-related e-bike discussions on Xiaohongshu, and how do the recorded speaker categories and stances shape the picture?

## Data and method

The team collected Xiaohongshu discussions across 18 hashtags, screened out noise, semantically coded the remaining comments, and compared six coding dimensions against human labels. The final workbook contains 20,314 comments nested in 2,533 threads. For this reproduction, columns E (speaker type) and F (stance) were counted separately, preserving the workbook's combined speaker category. Labels were translated for readability. The human-validation step in the original project matched 584 of the 606 annotated records to the model file. This is a record-matching count.

`aggregate-labels.csv` contains the two resulting frequency tables. Each dimension totals 20,314. The archive provides no public redistribution license for row-level posts or identifiers. The data shared here is limited to aggregate label counts, with credit to Class A, Team 02.

## Results

![Horizontal bar chart of nine speaker categories. Residents are the largest group, followed by e-bike owners.](figures/speaker.png)

The largest coded speaker group was residents (12,451 comments, 61.3%), followed by e-bike owners (4,559, 22.4%). The unit is a comment, so the figures do not count unique speakers.

![Horizontal bar chart of seven stance labels. Neutral and negative evaluation are the largest categories and have almost equal counts.](figures/stance.png)

The most frequent stance was neutral (4,084 comments), closely followed by negative evaluation (4,057). There were 1,941 comments coded as unclear about enforcement rules. That figure describes the collected discussions.

## Limitations

The corpus reflects one platform and the collection hashtags. Coverage is uneven, comments within a thread may be related, and multiple comments can refer to one incident. The automated coding can misread slang or irony. The distributions do not estimate population opinion or incident incidence across Guangzhou.

## Reproduce the figures

From this directory in Python 3.11 or later:

```sh
python -m pip install -r requirements.txt
python analysis.py
```

Both figures are generated from the included aggregate CSV. No sign-in or API key is required.
