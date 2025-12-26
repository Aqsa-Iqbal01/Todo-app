#!/usr/bin/env python3
"""
Todo CLI Application - Entry Point

This is the main entry point for the Todo CLI application.
The application provides a command-line interface for managing tasks.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from cli.menu import Menu


def main():
    """
    Main function to start the Todo CLI application.

    This function initializes the Menu class and runs the application.
    """
    menu = Menu()
    menu.run()


if __name__ == "__main__":
    main()