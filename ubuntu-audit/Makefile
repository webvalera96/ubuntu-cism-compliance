# Makefile — оболочка для запуска отчётов по всем таблицам
SHELL := /bin/bash

TABLES := \
	Makefile.1-initial-setup \
	Makefile.2-services \
	Makefile.3-network \
	Makefile.4-firewall \
	Makefile.5-access-control \
	Makefile.6-logging-auditing \
	Makefile.7-system-maintenance \
	Makefile.8-general-practices

.PHONY: all report list clean
all: report

report:
	@for mf in $(TABLES); do \
		echo "=== $$mf ==="; \
		$(MAKE) -f $$mf report || exit 1; \
	done

list:
	@for mf in $(TABLES); do \
		echo "=== $$mf ==="; \
		$(MAKE) -f $$mf list; \
	done

clean:
	@for mf in $(TABLES); do \
		$(MAKE) -f $$mf clean; \
	done
