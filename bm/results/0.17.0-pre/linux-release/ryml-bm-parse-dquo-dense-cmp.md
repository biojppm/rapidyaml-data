## parse benchmark: dquo-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dquo-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dquo-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dquo-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dquo-dense-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dquo-dense-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-dense: MB/s](./ryml-bm-parse-dquo-dense-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-dquo-dense-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-dense: CPU time](./ryml-bm-parse-dquo-dense-cmp-cpu_time_ms.png)](./ryml-bm-parse-dquo-dense-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                  parse benchmark: dquo-dense                                   |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  192.75 |  10.46x |  946.10% |          3.73 |       0.10x |     -90.44% |
| ryml.ievt_noresize  |  204.40 |  11.09x | 1009.34% |          3.52 |       0.09x |     -90.99% |
| ryml.tree           |  203.46 |  11.04x | 1004.25% |          3.53 |       0.09x |     -90.94% |
| libyaml_arena       |  122.39 |   6.64x |  564.23% |          5.87 |       0.15x |     -84.95% |
| libyaml_arena_reuse |  123.83 |   6.72x |  572.07% |          5.81 |       0.15x |     -85.12% |
| libfyaml_arena      |    0.98 |   0.05x |  -94.69% |        734.30 |      18.82x |    1782.04% |
| yamlcpp_arena       |   18.43 |   1.00x |    0.00% |         39.02 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

