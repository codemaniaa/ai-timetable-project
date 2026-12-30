# University timetable generator

A Python genetic algorithm assigns 80 sessions to five rooms across five weekdays. Each of eight sections takes five subjects twice per week. The program generates sample classes and writes one HTML timetable per section in a single file.

## Run the example

Python 3.12 is sufficient. The program uses only the standard library.

```sh
git clone https://github.com/codemaniaa/ai-timetable-project.git
cd ai-timetable-project
python timetableGA.py --seed 17
python -m unittest -v
```

Open `timetable_output.html` in a browser. Use `--output week.html` to change the filename. Seed 17 reached a score of 10,000 in generation 123 on Python 3.12.

## How it works

A candidate schedule has one entry per class. Tournament selection chooses parents, crossover combines their assignments and mutation changes a day, time or room.

The score starts at 10,000 and falls by 100 for each teacher, room or section collision, 300 for repeating a subject within a section on one day, and 500 per section missing a weekday.

The search is heuristic. If the best candidate still has penalties after 300 generations, the program exits with an error and leaves the output untouched. Try a different seed. The example assumes students remain in a single section and does not model individual electives or room capacity.
