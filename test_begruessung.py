# Tests für das Begrüßungsprogramm.

import unittest
from unittest.mock import patch

from begruessung import begruessung, frage_namen, main


class TestBegruessung(unittest.TestCase):

    def test_normaler_name(self):
        self.assertEqual(
            begruessung("Anna"),
            "Hallo, Anna! Schön, dass du da bist.",
        )

    def test_umlaute(self):
        # Umlaute im Namen müssen erhalten bleiben.
        self.assertEqual(
            begruessung("Jürgen Größer"),
            "Hallo, Jürgen Größer! Schön, dass du da bist.",
        )


class TestFrageNamen(unittest.TestCase):
    # patch ersetzt input(), damit niemand etwas eintippen muss.

    @patch("builtins.input", return_value="Anna")
    def test_normaler_name(self, falsches_input):
        self.assertEqual(frage_namen(), "Anna")
        # Es wird genau einmal mit dem richtigen Text gefragt.
        falsches_input.assert_called_once_with("Wie heißt du? ")

    @patch("builtins.input", return_value="  Anna  ")
    def test_leerzeichen_am_rand(self, falsches_input):
        self.assertEqual(frage_namen(), "Anna")

    @patch("builtins.input", side_effect=["", "   ", "Anna"])
    def test_leere_eingabe_dann_name(self, falsches_input):
        # Zwei leere Eingaben, erst die dritte enthält einen Namen.
        self.assertEqual(frage_namen(), "Anna")
        self.assertEqual(falsches_input.call_count, 3)

    @patch("builtins.input", return_value="Jörg")
    def test_umlaute(self, falsches_input):
        self.assertEqual(frage_namen(), "Jörg")


class TestMain(unittest.TestCase):

    @patch("builtins.print")
    @patch("builtins.input", return_value=" Anna ")
    def test_ausgabe(self, falsches_input, falsches_print):
        # Das unterste patch gehört zum ersten Parameter.
        main()
        falsches_print.assert_called_once_with(
            "Hallo, Anna! Schön, dass du da bist."
        )


if __name__ == "__main__":
    unittest.main()
