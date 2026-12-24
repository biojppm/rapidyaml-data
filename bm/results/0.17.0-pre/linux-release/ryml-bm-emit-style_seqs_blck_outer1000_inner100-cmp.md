## emit benchmark: style_seqs_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-emit-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve'>ryml_yaml_ievt_str_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-emit-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_str_reserve"/>

### emit benchmark: style_seqs_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner100: MB/s](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-emit-style_seqs_blck_outer1000_inner100: CPU time](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-emit-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.png)

```
+----------------------------------------------------------------------------------------------+
|                      emit benchmark: style_seqs_blck_outer1000_inner100                      |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| function          |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt         |  532.81 |  54.12x | 5311.50% |          1.48 |       0.02x |     -98.15% |
| ryml.tree         |  513.73 |  52.18x | 5117.70% |          1.54 |       0.02x |     -98.08% |
| fyaml_str_reserve |   34.18 |   3.47x |  247.20% |         23.08 |       0.29x |     -71.20% |
| fyaml_str         |   34.19 |   3.47x |  247.29% |         23.07 |       0.29x |     -71.21% |
| fyaml_ostream     |   30.65 |   3.11x |  211.28% |         25.74 |       0.32x |     -67.87% |
| yamlcpp_          |    9.85 |   1.00x |    0.00% |         80.13 |       1.00x |       0.00% |
+-------------------+---------+---------+----------+---------------+-------------+-------------+
```

