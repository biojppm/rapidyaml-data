## parse benchmark: syn-c0

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-c0-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-c0-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-c0

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-c0-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-c0-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-c0: MB/s](./ryml-bm-parse-syn-c0-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-syn-c0-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-c0: CPU time](./ryml-bm-parse-syn-c0-cmp-cpu_time_ms.png)](./ryml-bm-parse-syn-c0-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: syn-c0                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  142.35 |  10.82x |  981.60% |          6.67 |       0.09x |     -90.75% |
| ryml.ievt_noresize  |  145.20 |  11.03x | 1003.32% |          6.54 |       0.09x |     -90.94% |
| ryml.tree           |  145.54 |  11.06x | 1005.84% |          6.53 |       0.09x |     -90.96% |
| libyaml_arena       |   74.13 |   5.63x |  463.30% |         12.82 |       0.18x |     -82.25% |
| libyaml_arena_reuse |   76.41 |   5.81x |  480.61% |         12.43 |       0.17x |     -82.78% |
| libfyaml_arena      |    0.14 |   0.01x |  -98.95% |       6854.30 |      94.95x |    9395.05% |
| yamlcpp_arena       |   13.16 |   1.00x |    0.00% |         72.19 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

