## parse benchmark: style_seqs_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner10: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner10: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                       parse benchmark: style_seqs_blck_outer1000_inner10                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  152.97 |  25.73x | 2472.64% |          0.52 |       0.04x |     -96.11% |
| ryml.ievt_noresize  |  163.84 |  27.56x | 2655.55% |          0.48 |       0.04x |     -96.37% |
| ryml.tree           |  141.31 |  23.77x | 2276.65% |          0.56 |       0.04x |     -95.79% |
| libyaml_arena       |   49.24 |   8.28x |  728.07% |          1.60 |       0.12x |     -87.92% |
| libyaml_arena_reuse |   54.43 |   9.15x |  815.48% |          1.45 |       0.11x |     -89.08% |
| libfyaml_arena      |   26.95 |   4.53x |  353.30% |          2.93 |       0.22x |     -77.94% |
| yamlcpp_arena       |    5.95 |   1.00x |    0.00% |         13.27 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

