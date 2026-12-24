## parse benchmark: colon-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-early

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-early-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-early-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-early: MB/s](./ryml-bm-parse-colon-early-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-colon-early-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-early: CPU time](./ryml-bm-parse-colon-early-cmp-cpu_time_ms.png)](./ryml-bm-parse-colon-early-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: colon-early                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  490.44 |  33.19x | 3219.35% |          1.63 |       0.03x |     -96.99% |
| ryml.ievt_noresize  |  499.79 |  33.83x | 3282.64% |          1.60 |       0.03x |     -97.04% |
| ryml.tree           |  448.86 |  30.38x | 2937.91% |          1.78 |       0.03x |     -96.71% |
| libyaml_arena       |  109.69 |   7.42x |  642.36% |          7.30 |       0.13x |     -86.53% |
| libyaml_arena_reuse |  114.35 |   7.74x |  673.92% |          7.01 |       0.13x |     -87.08% |
| libfyaml_arena      |  281.54 |  19.06x | 1805.50% |          2.85 |       0.05x |     -94.75% |
| yamlcpp_arena       |   14.78 |   1.00x |    0.00% |         54.22 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

