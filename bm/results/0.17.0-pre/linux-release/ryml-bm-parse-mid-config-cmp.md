## parse benchmark: mid-config

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-config-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-config-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-config

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-config-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-config-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-config: MB/s](./ryml-bm-parse-mid-config-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-mid-config-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-config: CPU time](./ryml-bm-parse-mid-config-cmp-cpu_time_ms.png)](./ryml-bm-parse-mid-config-cmp-cpu_time_ms.png)

```
+-------------------------------------------------------------------------------------------------+
|                                   parse benchmark: mid-config                                   |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  316.33 |  30.44x |  2943.85% |          2.02 |       0.03x |     -96.71% |
| ryml.ievt_noresize  |  343.80 |  33.08x |  3208.23% |          1.86 |       0.03x |     -96.98% |
| ryml.tree           |  321.29 |  30.92x |  2991.58% |          1.99 |       0.03x |     -96.77% |
| libyaml_arena       |   65.79 |   6.33x |   533.09% |          9.72 |       0.16x |     -84.20% |
| libyaml_arena_reuse |   68.37 |   6.58x |   557.86% |          9.35 |       0.15x |     -84.80% |
| libfyaml_arena      | 2006.44 | 193.07x | 19206.95% |          0.32 |       0.01x |     -99.48% |
| yamlcpp_arena       |   10.39 |   1.00x |     0.00% |         61.51 |       1.00x |       0.00% |
+---------------------+---------+---------+-----------+---------------+-------------+-------------+
```

