#!/bin/bash
coverage run --source cfg_checker setup.py test && coverage report
