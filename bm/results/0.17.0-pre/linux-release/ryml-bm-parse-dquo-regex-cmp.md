## parse benchmark: dquo-regex

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dquo-regex-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dquo-regex-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dquo-regex

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dquo-regex-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dquo-regex-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-regex: MB/s](./ryml-bm-parse-dquo-regex-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dquo-regex-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-regex: CPU time](./ryml-bm-parse-dquo-regex-cmp-cpu_time_ms.png)](./ryml-bm-parse-dquo-regex-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dquo-regex                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  233.73 |  17.66x | 1665.69% |          1.21 |       0.06x |     -94.34% |
| ryml.ievt_noresize  |  231.47 |  17.49x | 1648.63% |          1.22 |       0.06x |     -94.28% |
| ryml.tree           |  232.82 |  17.59x | 1658.78% |          1.21 |       0.06x |     -94.31% |
| libyaml_arena       |   79.34 |   5.99x |  499.39% |          3.55 |       0.17x |     -83.32% |
| libyaml_arena_reuse |   80.55 |   6.09x |  508.50% |          3.50 |       0.16x |     -83.57% |
| libfyaml_arena      |    0.40 |   0.03x |  -97.01% |        711.79 |      33.43x |    3242.51% |
| yamlcpp_arena       |   13.24 |   1.00x |    0.00% |         21.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

