## parse benchmark: invNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invNames

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invNames-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invNames-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invNames: MB/s](./ryml-bm-parse-invNames-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-invNames-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invNames: CPU time](./ryml-bm-parse-invNames-cmp-cpu_time_ms.png)](./ryml-bm-parse-invNames-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                   parse benchmark: invNames                                    |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  206.95 |  31.97x | 3097.01% |        133.89 |       0.03x |     -96.87% |
| ryml.ievt_noresize  |  215.46 |  33.29x | 3228.52% |        128.60 |       0.03x |     -97.00% |
| ryml.tree           |  197.84 |  30.56x | 2956.37% |        140.05 |       0.03x |     -96.73% |
| libyaml_arena       |   51.50 |   7.96x |  695.61% |        538.00 |       0.13x |     -87.43% |
| libyaml_arena_reuse |   51.47 |   7.95x |  695.11% |        538.34 |       0.13x |     -87.42% |
| libfyaml_arena      |   22.22 |   3.43x |  243.24% |       1247.05 |       0.29x |     -70.87% |
| yamlcpp_arena       |    6.47 |   1.00x |    0.00% |       4280.40 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

