## parse benchmark: seq-hash

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-hash-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-hash-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-hash

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-hash-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-hash-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash: MB/s](./ryml-bm-parse-seq-hash-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-seq-hash-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash: CPU time](./ryml-bm-parse-seq-hash-cmp-cpu_time_ms.png)](./ryml-bm-parse-seq-hash-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: seq-hash                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  312.43 |  27.15x | 2615.17% |          3.51 |       0.04x |     -96.32% |
| ryml.ievt_noresize  |  322.21 |  28.00x | 2700.18% |          3.40 |       0.04x |     -96.43% |
| ryml.tree           |  306.20 |  26.61x | 2561.02% |          3.58 |       0.04x |     -96.24% |
| libyaml_arena       |   71.31 |   6.20x |  519.74% |         15.37 |       0.16x |     -83.86% |
| libyaml_arena_reuse |   74.24 |   6.45x |  545.18% |         14.77 |       0.15x |     -84.50% |
| libfyaml_arena      |  105.02 |   9.13x |  812.67% |         10.44 |       0.11x |     -89.04% |
| yamlcpp_arena       |   11.51 |   1.00x |    0.00% |         95.27 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

