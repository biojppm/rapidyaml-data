## parse benchmark: typeDogma

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeDogma-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeDogma-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeDogma

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeDogma-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeDogma-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeDogma: MB/s](./ryml-bm-parse-typeDogma-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-typeDogma-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeDogma: CPU time](./ryml-bm-parse-typeDogma-cmp-cpu_time_ms.png)](./ryml-bm-parse-typeDogma-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: typeDogma                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  151.69 |  28.91x | 2791.16% |        141.79 |       0.03x |     -96.54% |
| ryml.ievt_noresize  |  172.78 |  32.93x | 3192.96% |        124.49 |       0.03x |     -96.96% |
| ryml.tree           |  152.01 |  28.97x | 2797.25% |        141.50 |       0.03x |     -96.55% |
| libyaml_arena       |   38.29 |   7.30x |  629.71% |        561.80 |       0.14x |     -86.30% |
| libyaml_arena_reuse |   39.97 |   7.62x |  661.87% |        538.08 |       0.13x |     -86.87% |
| libfyaml_arena      |    0.93 |   0.18x |  -82.28% |      23134.90 |       5.64x |     464.34% |
| yamlcpp_arena       |    5.25 |   1.00x |    0.00% |       4099.48 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

