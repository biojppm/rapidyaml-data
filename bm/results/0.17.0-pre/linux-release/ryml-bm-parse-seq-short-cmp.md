## parse benchmark: seq-short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-short

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-short-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-short-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-short: MB/s](./ryml-bm-parse-seq-short-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-short-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-short: CPU time](./ryml-bm-parse-seq-short-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-short-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: seq-short                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  240.41 |  27.75x | 2674.77% |          3.74 |       0.04x |     -96.40% |
| ryml.ievt_noresize  |  247.40 |  28.55x | 2755.41% |          3.63 |       0.04x |     -96.50% |
| ryml.tree           |  227.95 |  26.31x | 2530.91% |          3.94 |       0.04x |     -96.20% |
| libyaml_arena       |   53.57 |   6.18x |  518.23% |         16.78 |       0.16x |     -83.82% |
| libyaml_arena_reuse |   55.86 |   6.45x |  544.71% |         16.10 |       0.16x |     -84.49% |
| libfyaml_arena      |   60.88 |   7.03x |  602.65% |         14.77 |       0.14x |     -85.77% |
| yamlcpp_arena       |    8.66 |   1.00x |    0.00% |        103.77 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

