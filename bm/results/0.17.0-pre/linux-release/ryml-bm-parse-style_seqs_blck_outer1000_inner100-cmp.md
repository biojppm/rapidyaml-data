## parse benchmark: style_seqs_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner100: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner100: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_seqs_blck_outer1000_inner100                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  161.35 |  27.97x | 2697.11% |          4.89 |       0.04x |     -96.42% |
| ryml.ievt_noresize  |  175.90 |  30.49x | 2949.33% |          4.49 |       0.03x |     -96.72% |
| ryml.tree           |  151.53 |  26.27x | 2526.89% |          5.21 |       0.04x |     -96.19% |
| libyaml_arena       |   50.50 |   8.75x |  775.48% |         15.62 |       0.11x |     -88.58% |
| libyaml_arena_reuse |   57.81 |  10.02x |  902.23% |         13.65 |       0.10x |     -90.02% |
| libfyaml_arena      |   28.08 |   4.87x |  386.85% |         28.09 |       0.21x |     -79.46% |
| yamlcpp_arena       |    5.77 |   1.00x |    0.00% |        136.77 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

