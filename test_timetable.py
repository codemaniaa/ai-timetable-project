import random
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import timetableGA as ga


class ScheduleTests(unittest.TestCase):
    def setUp(self):
        random.seed(17)
        self.classes = ga.generate_classes(ga.generate_students())

    def test_crossover_cannot_mutate_either_parent(self):
        a, b = [ga.create_chromosome(self.classes) for _ in range(2)]
        child = ga.crossover(a, b)
        for i, gene in enumerate(child):
            self.assertIsNot(gene, a[i])
            self.assertIsNot(gene, b[i])

    def test_reject_conflicting_export_without_overwriting(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "out.html"
            target.write_text("previous")
            gene = ga.random_gene(self.classes[0])
            with self.assertRaises(ValueError):
                ga.display_timetable_html([gene, gene], target)
            self.assertEqual(target.read_text(), "previous")

    def test_final_generation_is_scored(self):
        with patch.object(ga, "GENERATIONS", 1), patch.object(ga, "POPULATION_SIZE", 6), \
             patch.object(ga, "create_chromosome", return_value=[1]), \
             patch.object(ga, "fitness", side_effect=lambda x: x[0]), \
             patch.object(ga, "crossover", return_value=[2]), \
             patch.object(ga, "mutate", side_effect=lambda x: x):
            self.assertEqual(ga.genetic_algorithm(self.classes), [2])

    def test_feasible_schedule_renders_all_sessions(self):
        rows = []
        for index, section in enumerate(ga.SECTIONS):
            for day in ga.DAYS:
                for hour in (0, 1):
                    rows.append(dict(section=section, teacher=f"T{index}", day=day,
                                     slot=ga.SLOTS[hour + 2 * (index // 5)],
                                     room=ga.ROOMS[index % 5], subject=f"S{hour}"))
        self.assertEqual(ga.fitness(rows), 10000)
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "out.html"
            ga.display_timetable_html(rows, target)
            self.assertEqual(target.read_text(encoding="utf-8").count("<strong>"), 80)
