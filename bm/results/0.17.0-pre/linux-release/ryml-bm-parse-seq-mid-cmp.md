## parse benchmark: seq-mid

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-mid-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-mid-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-mid

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-mid-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-mid-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-mid: MB/s](./ryml-bm-parse-seq-mid-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-mid-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-mid: CPU time](./ryml-bm-parse-seq-mid-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-mid-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: seq-mid                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  318.47 |  28.40x | 2739.73% |          3.20 |       0.04x |     -96.48% |
| ryml.ievt_noresize  |  327.83 |  29.23x | 2823.18% |          3.11 |       0.03x |     -96.58% |
| ryml.tree           |  310.96 |  27.73x | 2672.79% |          3.28 |       0.04x |     -96.39% |
| libyaml_arena       |   69.48 |   6.20x |  519.51% |         14.67 |       0.16x |     -83.86% |
| libyaml_arena_reuse |   70.35 |   6.27x |  527.27% |         14.49 |       0.16x |     -84.06% |
| libfyaml_arena      |  102.23 |   9.12x |  811.55% |          9.97 |       0.11x |     -89.03% |
| yamlcpp_arena       |   11.21 |   1.00x |    0.00% |         90.89 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

