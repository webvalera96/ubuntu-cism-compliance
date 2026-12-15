# audit.mk — общий движок для всех Makefile-аудитов Ubuntu 24.04
SHELL := /bin/bash
PYTHON ?= python3
KIT_DIR := $(dir $(lastword $(MAKEFILE_LIST)))

TABLE_ID ?= 0
TABLE_TITLE ?= Таблица проверок
REPORT ?= reports/$(TABLE_ID)-report.md
AUDIT_DIR ?= .audit
TIMEOUT ?= 60

export TABLE_ID TABLE_TITLE REPORT AUDIT_DIR TIMEOUT

.DEFAULT_GOAL := report
.PHONY: all report list clean
all: report

report: $(CHECKS)
	@$(PYTHON) "$(KIT_DIR)audit.py" report

list:
	@printf '%s\n' $(CHECKS)

clean:
	@rm -rf "$(AUDIT_DIR)/$(TABLE_ID)" "$(REPORT)"
