# Veri seti entegrasyonu doğrulaması

28 Kasım 2026; Python 3.15.2. Önceki doğrulama kaydı backups/dataset_20261128/VERIFICATION.md içinde korunmuştur.

## python -m unittest discover -s tests -v

Çıkış kodu: 0

```text
test_all_source_fields_mapped (test_dataset_conversion.DatasetConversionTests.test_all_source_fields_mapped) ... ok
test_conversion_preserves_raw (test_dataset_conversion.DatasetConversionTests.test_conversion_preserves_raw) ... ok
test_invalid_source_rejected (test_dataset_conversion.DatasetConversionTests.test_invalid_source_rejected) ... ok
test_priority_order_preserved (test_dataset_conversion.DatasetConversionTests.test_priority_order_preserved) ... ok
test_add (test_pcb.PCBTests.test_add) ... ok
test_batch_atomic (test_pcb.PCBTests.test_batch_atomic) ... ok
test_dataset_and_reload (test_pcb.PCBTests.test_dataset_and_reload) ... ok
test_duplicate (test_pcb.PCBTests.test_duplicate) ... ok
test_empty_dataset (test_pcb.PCBTests.test_empty_dataset) ... ok
test_invalid_fields (test_pcb.PCBTests.test_invalid_fields) ... ok
test_invalid_lookup_identifiers (test_pcb.PCBTests.test_invalid_lookup_identifiers) ... ok
test_invalid_update_atomic (test_pcb.PCBTests.test_invalid_update_atomic) ... ok
test_json_collision_atomic (test_pcb.PCBTests.test_json_collision_atomic) ... ok
test_json_failures_atomic (test_pcb.PCBTests.test_json_failures_atomic) ... ok
test_list (test_pcb.PCBTests.test_list) ... ok
test_missing_constructor_field (test_pcb.PCBTests.test_missing_constructor_field) ... ok
test_nonexistent_update_delete (test_pcb.PCBTests.test_nonexistent_update_delete) ... ok
test_remove (test_pcb.PCBTests.test_remove) ... ok
test_search_existing (test_pcb.PCBTests.test_search_existing) ... ok
test_search_missing (test_pcb.PCBTests.test_search_missing) ... ok
test_storage_protected (test_pcb.PCBTests.test_storage_protected) ... ok
test_update (test_pcb.PCBTests.test_update) ... ok
test_valid_boundaries_and_states (test_pcb.PCBTests.test_valid_boundaries_and_states) ... ok

----------------------------------------------------------------------
Ran 23 tests in 0.037s

OK
```

## python member1_demo.py

Çıkış kodu: 0

```text
Loaded 25 processes.
{'pid': 1, 'process_name': 'P1', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 2, 'arrival_time': 0, 'remaining_time': 2}
{'pid': 2, 'process_name': 'P2', 'state': 'NEW', 'cpu_burst_time': 1, 'priority': 1, 'arrival_time': 1, 'remaining_time': 1}
{'pid': 3, 'process_name': 'P3', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 4, 'arrival_time': 1, 'remaining_time': 2}
{'pid': 4, 'process_name': 'P4', 'state': 'NEW', 'cpu_burst_time': 3, 'priority': 1, 'arrival_time': 1, 'remaining_time': 3}
{'pid': 5, 'process_name': 'P5', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 3, 'arrival_time': 1, 'remaining_time': 2}
{'pid': 6, 'process_name': 'P6', 'state': 'NEW', 'cpu_burst_time': 3, 'priority': 3, 'arrival_time': 2, 'remaining_time': 3}
{'pid': 7, 'process_name': 'P7', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 1, 'arrival_time': 2, 'remaining_time': 4}
{'pid': 8, 'process_name': 'P8', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 1, 'arrival_time': 2, 'remaining_time': 4}
{'pid': 9, 'process_name': 'P9', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 1, 'arrival_time': 3, 'remaining_time': 2}
{'pid': 10, 'process_name': 'P10', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 3, 'arrival_time': 4, 'remaining_time': 4}
{'pid': 11, 'process_name': 'P11', 'state': 'NEW', 'cpu_burst_time': 3, 'priority': 1, 'arrival_time': 5, 'remaining_time': 3}
{'pid': 12, 'process_name': 'P12', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 4, 'arrival_time': 5, 'remaining_time': 2}
{'pid': 13, 'process_name': 'P13', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 4, 'arrival_time': 6, 'remaining_time': 2}
{'pid': 14, 'process_name': 'P14', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 2, 'arrival_time': 6, 'remaining_time': 2}
{'pid': 15, 'process_name': 'P15', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 2, 'arrival_time': 8, 'remaining_time': 4}
{'pid': 16, 'process_name': 'P16', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 4, 'arrival_time': 9, 'remaining_time': 4}
{'pid': 17, 'process_name': 'P17', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 1, 'arrival_time': 11, 'remaining_time': 4}
{'pid': 18, 'process_name': 'P18', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 1, 'arrival_time': 12, 'remaining_time': 4}
{'pid': 19, 'process_name': 'P19', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 3, 'arrival_time': 14, 'remaining_time': 2}
{'pid': 20, 'process_name': 'P20', 'state': 'NEW', 'cpu_burst_time': 4, 'priority': 1, 'arrival_time': 15, 'remaining_time': 4}
{'pid': 21, 'process_name': 'P21', 'state': 'NEW', 'cpu_burst_time': 3, 'priority': 4, 'arrival_time': 16, 'remaining_time': 3}
{'pid': 22, 'process_name': 'P22', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 4, 'arrival_time': 18, 'remaining_time': 2}
{'pid': 23, 'process_name': 'P23', 'state': 'NEW', 'cpu_burst_time': 3, 'priority': 3, 'arrival_time': 22, 'remaining_time': 3}
{'pid': 24, 'process_name': 'P24', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 4, 'arrival_time': 23, 'remaining_time': 2}
{'pid': 25, 'process_name': 'P25', 'state': 'NEW', 'cpu_burst_time': 2, 'priority': 2, 'arrival_time': 24, 'remaining_time': 2}
Search: PCB(pid=999, process_name='Demo Process', state='NEW', cpu_burst_time=4, priority=3, arrival_time=0, remaining_time=4)
Update: PCB(pid=999, process_name='Demo Process', state='NEW', cpu_burst_time=4, priority=2, arrival_time=0, remaining_time=4)
Remove: PCB(pid=999, process_name='Demo Process', state='NEW', cpu_burst_time=4, priority=2, arrival_time=0, remaining_time=4)
Expected validation error: Duplicate pid: 1.
Final count: 25
```

## python convert_dataset.py

Çıkış kodu: 0

```text
Existing JSON already matches all 25 source records.
```

## python -m compileall -q .

Çıkış kodu: 0

```text
```

## Kapsam ve sonuç

23 test başarılı. Ham kaynak 499 bayt; ikinci indirmeyle bayt eşitliği doğrulandı. 25 kaynak satırının her biri yedi alanlı JSON kaydıyla karşılaştırıldı. 25 benzersiz PID ve geçerli değerler doğrulandı. Hiçbir kayıt düşürülmedi. Model, yönetici, yükleyici ve yerel demo main.py korunup member1_demo.py olarak eklendi. Yalnızca Üye 1 veri seti, dönüşüm, test ve belgeleri güncellendi. Üye 2/3 sorumlulukları uygulanmadı.
