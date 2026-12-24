## parse benchmark: style_seqs_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner1000: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner1000: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_seqs_blck_outer1000_inner1000                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  161.73 |  29.42x | 2842.49% |         48.79 |       0.03x |     -96.60% |
| ryml.ievt_noresize  |  177.56 |  32.31x | 3130.55% |         44.44 |       0.03x |     -96.90% |
| ryml.tree           |  147.76 |  26.88x | 2588.41% |         53.40 |       0.04x |     -96.28% |
| libyaml_arena       |   35.21 |   6.41x |  540.55% |        224.11 |       0.16x |     -84.39% |
| libyaml_arena_reuse |   57.21 |  10.41x |  940.93% |        137.91 |       0.10x |     -90.39% |
| libfyaml_arena      |   28.06 |   5.11x |  410.62% |        281.14 |       0.20x |     -80.42% |
| yamlcpp_arena       |    5.50 |   1.00x |    0.00% |       1435.54 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

