## parse benchmark: seq-c256

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c256-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c256-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c256

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c256-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c256-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c256: MB/s](./ryml-bm-parse-seq-c256-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c256-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c256: CPU time](./ryml-bm-parse-seq-c256-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-c256-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: seq-c256                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  434.12 |  31.19x | 3018.95% |          1.79 |       0.03x |     -96.79% |
| ryml.ievt_noresize  |  448.98 |  32.26x | 3125.75% |          1.73 |       0.03x |     -96.90% |
| ryml.tree           |  440.77 |  31.67x | 3066.75% |          1.76 |       0.03x |     -96.84% |
| libyaml_arena       |   92.97 |   6.68x |  567.96% |          8.36 |       0.15x |     -85.03% |
| libyaml_arena_reuse |   93.15 |   6.69x |  569.22% |          8.34 |       0.15x |     -85.06% |
| libfyaml_arena      |  173.41 |  12.46x | 1145.87% |          4.48 |       0.08x |     -91.97% |
| yamlcpp_arena       |   13.92 |   1.00x |    0.00% |         55.82 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

