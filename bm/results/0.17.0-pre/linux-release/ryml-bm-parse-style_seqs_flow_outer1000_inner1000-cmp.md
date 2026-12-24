## parse benchmark: style_seqs_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                      parse benchmark: style_seqs_flow_outer1000_inner1000                      |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  132.78 |  39.13x | 3813.24% |         29.33 |       0.03x |     -97.44% |
| ryml.ievt_noresize  |  154.86 |  45.64x | 4463.81% |         25.15 |       0.02x |     -97.81% |
| ryml.tree           |  109.78 |  32.35x | 3135.38% |         35.47 |       0.03x |     -96.91% |
| libyaml_arena       |   20.97 |   6.18x |  518.08% |        185.67 |       0.16x |     -83.82% |
| libyaml_arena_reuse |   30.10 |   8.87x |  787.15% |        129.36 |       0.11x |     -88.73% |
| libfyaml_arena      |   14.74 |   4.34x |  334.29% |        264.25 |       0.23x |     -76.97% |
| yamlcpp_arena       |    3.39 |   1.00x |    0.00% |       1147.59 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

