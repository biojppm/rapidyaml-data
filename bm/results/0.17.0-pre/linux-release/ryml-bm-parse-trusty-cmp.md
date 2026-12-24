## parse benchmark: trusty

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-trusty-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-trusty-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: trusty

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-trusty-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-trusty-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-trusty: MB/s](./ryml-bm-parse-trusty-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-trusty-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-trusty: CPU time](./ryml-bm-parse-trusty-cmp-cpu_time_ms.png)](./ryml-bm-parse-trusty-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                    parse benchmark: trusty                                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  249.10 |  25.13x | 2412.69% |          0.24 |       0.04x |     -96.02% |
| ryml.ievt_noresize  |  263.95 |  26.63x | 2562.54% |          0.23 |       0.04x |     -96.24% |
| ryml.tree           |  238.45 |  24.05x | 2305.29% |          0.25 |       0.04x |     -95.84% |
| libyaml_arena       |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| libyaml_arena_reuse |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| libfyaml_arena      |   35.56 |   3.59x |  258.75% |          1.67 |       0.28x |     -72.13% |
| yamlcpp_arena       |    9.91 |   1.00x |    0.00% |          6.00 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

