## parse benchmark: dq-prefixrep

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefixrep-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefixrep-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefixrep

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefixrep-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefixrep-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep: MB/s](./ryml-bm-parse-dq-prefixrep-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefixrep-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep: CPU time](./ryml-bm-parse-dq-prefixrep-cmp-cpu_time_ms.png)](./ryml-bm-parse-dq-prefixrep-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: dq-prefixrep                                  |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  288.10 |  11.74x | 1073.86% |          2.59 |       0.09x |     -91.48% |
| ryml.ievt_noresize  |  259.43 |  10.57x |  957.05% |          2.88 |       0.09x |     -90.54% |
| ryml.tree           |  259.85 |  10.59x |  958.77% |          2.87 |       0.09x |     -90.56% |
| libyaml_arena       |  207.09 |   8.44x |  743.78% |          3.60 |       0.12x |     -88.15% |
| libyaml_arena_reuse |  205.42 |   8.37x |  736.96% |          3.63 |       0.12x |     -88.05% |
| libfyaml_arena      |  114.71 |   4.67x |  367.39% |          6.50 |       0.21x |     -78.60% |
| yamlcpp_arena       |   24.54 |   1.00x |    0.00% |         30.39 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

