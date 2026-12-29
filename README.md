# Left and right, in numbers

The words come from a seating plan. In the French assembly of 1789, those who wanted to keep the king sat on the right of the chair, and those who didn't sat on the left. Everything since has been built on that accident.

This project treats left and right not as two teams but as **coordinates that move**. It uses real data to ask four questions, and draws ten charts.

![How the meaning of left and right changed](figures/1_origins_timeline.png)

## 1. The words keep changing

Free trade was a left-wing cause in the 1840s and is often a right-wing one now. The first chart puts the moments when the meaning shifted on one timeline.

## 2. The economic axis

The top rate of American income tax was 94% in 1944 and is 37% today. Over the same decades, inequality rose. The two curves do mirror each other.

**Be careful with that.** Two lines moving together don't prove that one caused the other. The chart is drawn so you can see the relationship, not so you can conclude from it.

![As top taxes fell, inequality rose](figures/3_inequality_vs_tax.png)

## 3. Parties drift

Political scientists read every party manifesto and score it. The score is called **RILE**, which simply counts right-leaning statements minus left-leaning ones. Plotted over 40 years, you can watch parties walk across the spectrum.

## 4. It's a map, not a line

One line can't hold it. Someone may want a large welfare state *and* strict social rules. So there are two axes: how much the state should do in the economy, and how much it should allow in private life.

![The two axes](figures/6_political_compass.png)

## Does one side govern better?

Here I follow a famous study by Blinder and Watson (2016), which compared the American economy under Democratic and Republican presidents from 1949 to 2013.

**Only three differences clear the usual bar** of being unlikely to be chance: growth, job creation and the change in unemployment. On all three, the economy did measurably better under Democratic presidents. Growth was 4.33% against 2.54%.

**Four others don't clear it**, including share returns and inflation. They look impressive and could easily be noise.

**And it doesn't carry over.** Ask the same question in Britain, and Labour and Conservative governments differ by 2.26% against 2.50% in growth, which is nothing. So whatever is behind the American gap, it isn't "left governments are better at growth".

Nobody in these studies claims to know why. Presidents inherit oil prices and wars they didn't choose.

## Try it yourself

```bash
git clone https://github.com/ralegionc/Left-wing-versus-right-wing-government-analysis
cd Left-wing-versus-right-wing-government-analysis
pip install -r requirements.txt
python src/main.py
```

All the data is in the folder `data` as plain tables you can open in a spreadsheet. The run prints the findings and rebuilds the ten charts.

## What it can't tell you

- **It can't tell you who to vote for.** Which measures matter is a judgement, not a calculation.
- **A president isn't a policy.** Tenure studies compare who held the office, not what was passed.
- **The two axes are from expert surveys,** so where an ideology sits is somebody's reading.
- **The sample is small.** Fourteen presidents is not many.

## Finding your way around the code

| File | What it does |
|---|---|
| `src/loaders.py` | Reads the tables in `data` |
| `src/analysis.py` | The findings about the spectrum |
| `src/tenure.py` | Left and right governments compared |
| `src/figures.py` | Draws the charts |
| `src/main.py` | Runs all of it |

Start with `tenure.py`.

## Want the details?

The [technical write-up](docs/TECHNICAL.md) lists every source and study.
